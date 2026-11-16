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
TYPES = {"string": str, "object": dict, "array": list, "boolean": bool, "number": (int, float)}


def load_json(root, rel, errors):
    path = root / rel
    if not path.is_file():
        errors.append(f"missing {rel}")
        return None
    try:
        return json.loads(path.read_text())
    except json.JSONDecodeError as err:
        errors.append(f"{rel}: invalid JSON ({err})")
        return None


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


def frontmatter(path):
    match = re.match(r"^---\n(.*?)\n---\n", path.read_text(), re.S)
    return (yaml.safe_load(match.group(1)) or {}) if match else {}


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
    if not (market.get("owner") or {}).get("name"):
        errors.append("marketplace.json: missing owner.name")
    if not market.get("plugins"):
        errors.append("marketplace.json: lists no plugins")
    for entry in market.get("plugins", []):
        source = str(entry.get("source", ""))
        folder = root if source in (".", "./") else root / source.removeprefix("./")
        manifest = load_json(folder, ".claude-plugin/plugin.json", []) if folder.is_dir() else None
        if manifest is None:
            errors.append(f"marketplace.json: plugin {entry.get('name')!r} source {source!r} has no .claude-plugin/plugin.json")
        elif entry.get("name") != manifest.get("name"):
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
        fields = frontmatter(skill_md)
        if fields.get("name") != skill.name:
            errors.append(f"skills/{skill.name}: frontmatter name {fields.get('name')!r} does not match the folder")
        if not fields.get("description"):
            errors.append(f"skills/{skill.name}: missing description")
    return errors


def check_invocation_agrees(root):
    errors = []
    for skill_md in sorted(root.glob("skills/*/SKILL.md")):
        skill = skill_md.parent
        user_only = frontmatter(skill_md).get("disable-model-invocation") is True
        openai_yaml = skill / "agents/openai.yaml"
        metadata = (yaml.safe_load(openai_yaml.read_text()) or {}) if openai_yaml.is_file() else {}
        implicit = (metadata.get("policy") or {}).get("allow_implicit_invocation", True)
        if user_only and implicit is not False:
            errors.append(f"skills/{skill.name}: disable-model-invocation is true, so agents/openai.yaml needs policy.allow_implicit_invocation: false for Codex")
        if not user_only and implicit is False:
            errors.append(f"skills/{skill.name}: agents/openai.yaml hides it from Codex, but SKILL.md lets Cursor and Claude Code pick it")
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


def check_readme_install(root):
    readme = root / "README.md"
    if not readme.is_file():
        return ["missing README.md"]
    errors = []
    commands = [line.strip() for block in re.findall(r"```(?:bash|sh)?\n(.*?)```", readme.read_text(), re.S) for line in block.splitlines()]
    seen = set()
    for command in commands:
        try:
            words = shlex.split(command)
        except ValueError:
            words = command.split()
        if "ln" in words and "-s" in words:
            errors.append(f"README.md: `{command}` makes a symlink; Cursor does not load a symlinked plugin")
        if words[:3] == ["gh", "repo", "clone"] or words[:2] == ["git", "clone"]:
            seen.add("clone")
            if words[-1] != INSTALL_PATH:
                errors.append(f"README.md: `{command}` clones to {words[-1]}, not {INSTALL_PATH}")
        if words[:4] in (["claude", "plugin", "marketplace", "add"], ["codex", "plugin", "marketplace", "add"]):
            seen.add(words[0])
            if words[-1] != INSTALL_PATH:
                errors.append(f"README.md: `{command}` adds {words[-1]}, not {INSTALL_PATH}")
    for step, label in (("clone", "clone command"), ("claude", "Claude Code marketplace add"), ("codex", "Codex marketplace add")):
        if step not in seen:
            errors.append(f"README.md: install steps have no {label}")
    return errors


CHECKS = {
    "Cursor manifest matches the Cursor plugin schema": check_cursor_manifest,
    "Cursor and Claude Code manifests agree": check_manifests_agree,
    "marketplace.json points at a plugin": check_marketplace,
    "skills have a name and a description": check_skills,
    "user-invoked setting agrees across tools": check_invocation_agrees,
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
