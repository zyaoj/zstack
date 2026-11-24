"""Check that zstack installs the same way in Cursor, Claude Code, and Codex.

Run from anywhere: python3 scripts/check.py [repo-root]
"""

import json
import os
import re
import shlex
import sys
from pathlib import Path

import yaml

INSTALL_PATH = "~/.cursor/plugins/local/zstack"
SCHEMA_PATH = Path(__file__).with_name("cursor-plugin.schema.json")
KEBAB = re.compile(r"^[a-z0-9]([a-z0-9.-]*[a-z0-9])?$")
SHARED_FIELDS = ("name", "version", "description")
ROUTER = "ask-z"
SKILL_LINK = re.compile(r"\]\(\.\./([^/)]+)/SKILL\.md\)")
MODEL_TRIGGER = "Use when "
TYPES = {"string": str, "object": dict, "array": list, "boolean": bool, "number": (int, float)}


class Yaml12Loader(yaml.SafeLoader):
    """Read booleans the way Codex's serde_yaml does: only true or false, in any case form."""


Yaml12Loader.yaml_implicit_resolvers = {
    first: [(tag, regexp) for tag, regexp in resolvers if tag != "tag:yaml.org,2002:bool"]
    for first, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}
Yaml12Loader.add_implicit_resolver(
    "tag:yaml.org,2002:bool", re.compile(r"^(?:true|True|TRUE|false|False|FALSE)$"), list("tTfF")
)


def type_name(value):
    return "null" if value is None else type(value).__name__


def load_json(root, rel, errors):
    path = root / rel
    if not path.is_file():
        errors.append(f"missing {rel}")
        return None
    try:
        data = json.loads(path.read_text())
    except json.JSONDecodeError as err:
        errors.append(f"{rel}: invalid JSON ({err})")
        return None
    if not isinstance(data, dict):
        errors.append(f"{rel}: must be a JSON object, not {type_name(data)}")
        return None
    return data


def load_yaml_mapping(text, label, errors):
    try:
        data = yaml.load(text, Loader=Yaml12Loader)
    except yaml.YAMLError as err:
        errors.append(f"{label}: invalid YAML ({err})")
        return None
    if data is None:
        return {}
    if not isinstance(data, dict):
        errors.append(f"{label}: must be a YAML mapping, not {type_name(data)}")
        return None
    return data


def frontmatter(skill_md, errors):
    label = f"skills/{skill_md.parent.name}/SKILL.md frontmatter"
    match = re.match(r"^---\n(.*?)\n---\n", skill_md.read_text(), re.S)
    if not match:
        errors.append(f"{label}: missing")
        return None
    fields = load_yaml_mapping(match.group(1), label, errors)
    if fields is not None and not isinstance(fields.get("disable-model-invocation", False), bool):
        errors.append(f"{label}: disable-model-invocation must be true or false")
        return None
    return fields


def codex_metadata(openai_yaml, errors):
    """Mirror Codex: a file that fails its parse is ignored whole, so the skill becomes model-invoked."""
    label = f"skills/{openai_yaml.parent.parent.name}/agents/openai.yaml"
    metadata = load_yaml_mapping(openai_yaml.read_text(), label, errors)
    if metadata is None:
        return None
    for section in ("interface", "policy"):
        if not isinstance(metadata.get(section, {}), dict):
            errors.append(f"{label}: {section} must be a mapping, not {type_name(metadata[section])}")
            return None
    implicit = metadata.get("policy", {}).get("allow_implicit_invocation", True)
    if not isinstance(implicit, bool):
        errors.append(f"{label}: policy.allow_implicit_invocation must be true or false; Codex ignores the file and lets the model pick the skill")
        return None
    return metadata


def schema_errors(value, node, defs, where):
    if "$ref" in node:
        node = {**defs[node["$ref"].rsplit("/", 1)[-1]], **{k: v for k, v in node.items() if k != "$ref"}}
    if "oneOf" in node:
        matches = [option for option in node["oneOf"] if not schema_errors(value, option, defs, where)]
        return [] if len(matches) == 1 else [f"{where}: must match exactly one allowed form"]
    if "const" in node and value != node["const"]:
        return [f"{where}: must be {node['const']!r}"]
    expected = node.get("type")
    if expected and not isinstance(value, TYPES[expected]):
        return [f"{where}: must be a {expected}"]
    errors = []
    if isinstance(value, str):
        if len(value) < node.get("minLength", 0):
            errors.append(f"{where}: must not be empty")
        if "pattern" in node and not re.search(node["pattern"], value):
            errors.append(f"{where}: does not match {node['pattern']}")
        if node.get("format") == "uri" and not re.match(r"^[a-z][a-z0-9+.-]*://", value):
            errors.append(f"{where}: must be a URI")
        if node.get("format") == "email" and "@" not in value:
            errors.append(f"{where}: must be an email address")
    if isinstance(value, list):
        if node.get("uniqueItems") and len(set(map(json.dumps, value))) != len(value):
            errors.append(f"{where}: items must be unique")
        for index, item in enumerate(value):
            errors += schema_errors(item, node.get("items", {}), defs, f"{where}[{index}]")
    if isinstance(value, dict):
        if len(value) < node.get("minProperties", 0):
            errors.append(f"{where}: needs at least {node['minProperties']} field(s)")
        errors += [f"{where}: missing {key}" for key in node.get("required", []) if key not in value]
        properties = node.get("properties", {})
        extra = node.get("additionalProperties", True)
        for key, item in value.items():
            if key in properties:
                errors += schema_errors(item, properties[key], defs, f"{where}.{key}")
            elif extra is False:
                errors.append(f"{where}: unknown field {key}")
            elif isinstance(extra, dict):
                errors += schema_errors(item, extra, defs, f"{where}.{key}")
    return errors


def check_cursor_manifest(root):
    errors = []
    manifest = load_json(root, ".cursor-plugin/plugin.json", errors)
    if manifest is not None:
        schema = json.loads(SCHEMA_PATH.read_text())
        errors += schema_errors(manifest, schema, schema.get("$defs", {}), ".cursor-plugin/plugin.json")
    return errors


def check_manifests_agree(root):
    errors = []
    cursor = load_json(root, ".cursor-plugin/plugin.json", [])
    claude = load_json(root, ".claude-plugin/plugin.json", errors)
    if claude is None:
        return errors
    if not KEBAB.match(str(claude.get("name", ""))):
        errors.append(".claude-plugin/plugin.json: name must be lowercase kebab-case")
    for field in SHARED_FIELDS if cursor else ():
        if cursor.get(field) != claude.get(field):
            errors.append(f"plugin.json files disagree on {field}: Cursor {cursor.get(field)!r}, Claude Code {claude.get(field)!r}")
    return errors


def check_marketplace(root):
    errors = []
    market = load_json(root, ".claude-plugin/marketplace.json", errors)
    if market is None:
        return errors
    if not market.get("name"):
        errors.append("marketplace.json: missing name")
    owner = market.get("owner")
    if not isinstance(owner, dict) or not owner.get("name"):
        errors.append("marketplace.json: owner must be an object with a name")
    plugins = market.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        errors.append("marketplace.json: plugins must be a non-empty list")
        return errors
    for index, entry in enumerate(plugins):
        if not isinstance(entry, dict):
            errors.append(f"marketplace.json: plugins[{index}] must be an object, not {type_name(entry)}")
            continue
        source = str(entry.get("source", ""))
        folder = root if source in (".", "./") else root / source.removeprefix("./")
        if not (folder / ".claude-plugin/plugin.json").is_file():
            errors.append(f"marketplace.json: plugin {entry.get('name')!r} source {source!r} has no .claude-plugin/plugin.json")
            continue
        manifest = load_json(folder, ".claude-plugin/plugin.json", [])
        if manifest is not None and entry.get("name") != manifest.get("name"):
            errors.append(f"marketplace.json: plugin {entry.get('name')!r} does not match manifest name {manifest.get('name')!r}")
    return errors


def check_skills(root):
    errors = []
    skills_dir = root / "skills"
    skills = sorted(p for p in skills_dir.iterdir() if p.is_dir()) if skills_dir.is_dir() else []
    if not skills:
        errors.append("skills/: no skills")
    for skill in skills:
        skill_md = skill / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"skills/{skill.name}: missing SKILL.md")
            continue
        fields = frontmatter(skill_md, errors)
        if fields is None:
            continue
        if fields.get("name") != skill.name:
            errors.append(f"skills/{skill.name}: frontmatter name {fields.get('name')!r} does not match the folder")
        if not isinstance(fields.get("description"), str) or not fields["description"].strip():
            errors.append(f"skills/{skill.name}: description must be a non-empty string")
    return errors


def check_invocation_agrees(root):
    errors = []
    for skill_md in sorted(root.glob("skills/*/SKILL.md")):
        skill = skill_md.parent
        fields = frontmatter(skill_md, [])
        if fields is None:
            continue
        user_only = fields.get("disable-model-invocation") is True
        openai_yaml = skill / "agents/openai.yaml"
        metadata = codex_metadata(openai_yaml, errors) if openai_yaml.is_file() else {}
        if metadata is None:
            continue
        implicit = metadata.get("policy", {}).get("allow_implicit_invocation", True)
        if user_only and implicit is not False:
            errors.append(f"skills/{skill.name}: disable-model-invocation is true, so agents/openai.yaml needs policy.allow_implicit_invocation: false for Codex")
        if not user_only and implicit is False:
            errors.append(f"skills/{skill.name}: agents/openai.yaml hides it from Codex, but SKILL.md lets Cursor and Claude Code pick it")
    return errors


def check_model_invoked_triggers(root):
    """A skill the agent starts itself fires on its description alone, so the description must say when."""
    errors = []
    for skill_md in sorted(root.glob("skills/*/SKILL.md")):
        skill = skill_md.parent
        fields = frontmatter(skill_md, [])
        if not fields or fields.get("disable-model-invocation") is True or not isinstance(fields.get("description"), str):
            continue
        openai_yaml = skill / "agents/openai.yaml"
        metadata = codex_metadata(openai_yaml, []) if openai_yaml.is_file() else {}
        if metadata is None or metadata.get("policy", {}).get("allow_implicit_invocation", True) is False:
            continue
        if not fields["description"].startswith(MODEL_TRIGGER):
            errors.append(f"skills/{skill.name}: the agent starts this skill itself, so its description must start with {MODEL_TRIGGER!r} and say when it applies")
    return errors


def check_router(root):
    """The router links each skill by relative path, so the agent can open the file it recommends."""
    rel = f"skills/{ROUTER}/SKILL.md"
    if not (root / rel).is_file():
        return [f"missing {rel}"]
    linked = set(SKILL_LINK.findall((root / rel).read_text()))
    skills = {p.parent.name for p in root.glob("skills/*/SKILL.md")} - {ROUTER}
    errors = [f"{rel}: never links skills/{name}/SKILL.md, so the user never hears of it" for name in sorted(skills - linked)]
    errors += [f"{rel}: links ../{name}/SKILL.md, which does not exist" for name in sorted(linked - skills - {ROUTER})]
    return errors


def session_start_commands(root, hooks_path, errors):
    hooks = load_json(root, hooks_path, errors) or {}
    events = hooks.get("hooks")
    groups = events.get("SessionStart") if isinstance(events, dict) else None
    return [
        handler.get("command", "")
        for group in (groups if isinstance(groups, list) else [])
        if isinstance(group, dict)
        for handler in group.get("hooks", [])
        if isinstance(handler, dict)
    ]


def check_rules(root):
    """Cursor loads rules/*.md itself. Claude Code and Codex get each rule from a SessionStart hook in the file that the Claude Code manifest names."""
    errors = []
    manifest = load_json(root, ".claude-plugin/plugin.json", [])
    rules = sorted(root.glob("rules/*.md"))
    if manifest is None or not rules and "hooks" not in manifest:
        return errors
    hooks_path = manifest.get("hooks")
    if not isinstance(hooks_path, str):
        errors.append(".claude-plugin/plugin.json: hooks must name a hooks file; Claude Code and Codex read an inline hooks object in different shapes")
        return errors
    commands = " ".join(session_start_commands(root, hooks_path.removeprefix("./"), errors))
    for rule in rules:
        rel = f"rules/{rule.name}"
        match = re.match(r"^---\n(.*?)\n---\n", rule.read_text(), re.S)
        fields = load_yaml_mapping(match.group(1), f"{rel} frontmatter", errors) if match else None
        if not fields or fields.get("alwaysApply") is not True:
            errors.append(f"{rel}: needs frontmatter with alwaysApply: true, or Cursor does not load it in every chat")
        if f"${{CLAUDE_PLUGIN_ROOT}}/{rel}" not in commands:
            errors.append(f"{rel}: no SessionStart hook in {hooks_path} prints it, so Claude Code and Codex never see it")
    for rel in sorted(set(re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/(rules/[^\s\"']+)", commands))):
        if not (root / rel).is_file():
            errors.append(f"{hooks_path}: the SessionStart hook prints {rel}, which does not exist")
    return errors


def check_no_symlinks(root):
    errors = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        for name in dirnames + filenames:
            path = Path(dirpath, name)
            if path.is_symlink():
                errors.append(f"{path.relative_to(root)}: symlink in the repo; Codex drops symlinks on install")
    return errors


def shell_words(command):
    try:
        return shlex.split(command)
    except ValueError:
        return command.split()


def code_commands(markdown):
    return [line.strip() for block in re.findall(r"```(?:bash|sh)?\n(.*?)```", markdown, re.S) for line in block.splitlines() if line.strip()]


def install_section(markdown):
    match = re.search(r"^## Install\b.*?$(.*?)(?=^## |\Z)", markdown, re.S | re.M)
    return match.group(1) if match else ""


def plugin_selector(root):
    claude = load_json(root, ".claude-plugin/plugin.json", []) or {}
    market = load_json(root, ".claude-plugin/marketplace.json", []) or {}
    return f"{claude.get('name', 'zstack')}@{market.get('name', 'zyaoj')}"


def check_readme_install(root):
    readme = root / "README.md"
    if not readme.is_file():
        return ["missing README.md"]
    errors = []
    text = readme.read_text()
    for command in code_commands(text):
        words = shell_words(command)
        if "ln" in words and "-s" in words:
            errors.append(f"README.md: `{command}` makes a symlink; Cursor does not load a symlinked plugin")
        if words[:3] == ["gh", "repo", "clone"] or words[:2] == ["git", "clone"]:
            if words[-1] != INSTALL_PATH:
                errors.append(f"README.md: `{command}` clones to {words[-1]}, not {INSTALL_PATH}")
        if words[1:4] == ["plugin", "marketplace", "add"] and words[-1] != INSTALL_PATH:
            errors.append(f"README.md: `{command}` adds {words[-1]}, not {INSTALL_PATH}")
    selector = plugin_selector(root)
    required = {
        "clone into the Cursor plugin folder": lambda w: (w[:3] == ["gh", "repo", "clone"] or w[:2] == ["git", "clone"]) and w[-1] == INSTALL_PATH,
        "Claude Code marketplace add": lambda w: w[:4] == ["claude", "plugin", "marketplace", "add"] and w[-1] == INSTALL_PATH,
        f"Claude Code `claude plugin install {selector}`": lambda w: w[:3] == ["claude", "plugin", "install"] and w[-1] == selector,
        "Codex marketplace add": lambda w: w[:4] == ["codex", "plugin", "marketplace", "add"] and w[-1] == INSTALL_PATH,
        f"Codex `codex plugin add {selector}`": lambda w: w[:3] == ["codex", "plugin", "add"] and w[-1] == selector,
    }
    install_words = [shell_words(command) for command in code_commands(install_section(text))]
    for label, matches in required.items():
        if not any(matches(words) for words in install_words):
            errors.append(f"README.md: the Install section has no {label}")
    return errors


CHECKS = {
    "Cursor manifest matches the Cursor plugin schema": check_cursor_manifest,
    "Cursor and Claude Code manifests agree": check_manifests_agree,
    "marketplace.json points at a plugin": check_marketplace,
    "skills have a name and a description": check_skills,
    "user-invoked setting agrees across tools": check_invocation_agrees,
    "model-invoked skills say when they apply": check_model_invoked_triggers,
    "ask-z maps every skill": check_router,
    "rules reach every tool": check_rules,
    "no symlinks in the repo": check_no_symlinks,
    "README installs every tool from one path": check_readme_install,
}


def run(root):
    return {title: check(root) for title, check in CHECKS.items()}


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)
    failed = 0
    for title, errors in run(root).items():
        print(f"{'FAIL' if errors else 'ok  '} {title}")
        for error in errors:
            print(f"     {error}")
        failed += bool(errors)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
