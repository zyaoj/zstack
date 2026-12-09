import ast
import json
import os
import re
import shutil
import tempfile
import unittest
from pathlib import Path

import bump
import check

REPO = Path(__file__).resolve().parent.parent


class CheckTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "zstack"
        shutil.copytree(REPO, self.root, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        self.skill = sorted(p.name for p in (self.root / "skills").iterdir() if p.is_dir() and p.name != check.ROUTER)[0]
        user_only = sorted(p.parent.parent.name for p in (self.root / "skills").glob("*/agents/openai.yaml"))
        self.user_skill = user_only[0] if user_only else None
        model = sorted(p.parent.name for p in (self.root / "skills").glob("*/SKILL.md") if "disable-model-invocation: true" not in p.read_text())
        self.model_skill = model[0] if model else None
        agents = sorted(p.name for p in (self.root / "agents").glob("*.md"))
        self.agent = f"agents/{agents[0]}" if agents else None

    def need_user_skill(self):
        if self.user_skill is None:
            self.skipTest("needs a user-invoked skill with agents/openai.yaml")
        return self.user_skill

    def need_model_skill(self):
        if self.model_skill is None:
            self.skipTest("needs a model-invoked skill")
        return self.model_skill

    def need_agent(self):
        if self.agent is None:
            self.skipTest("needs an agent in agents/")
        return self.agent

    def skill_md(self, skill=None):
        return f"skills/{skill or self.skill}/SKILL.md"

    def sub(self, rel, pattern, new):
        path = self.root / rel
        text, count = re.subn(pattern, new, path.read_text(), count=1, flags=re.M)
        self.assertEqual(count, 1, f"pattern {pattern!r} not found in {rel}")
        path.write_text(text)

    def tearDown(self):
        self.tmp.cleanup()

    def edit_json(self, rel, change):
        path = self.root / rel
        data = json.loads(path.read_text())
        change(data)
        path.write_text(json.dumps(data))

    def replace(self, rel, old, new):
        path = self.root / rel
        text = path.read_text()
        self.assertIn(old, text, f"fixture text not found in {rel}")
        path.write_text(text.replace(old, new))

    def assert_fails(self, title, expected, also=()):
        results = check.run(self.root)
        self.assertTrue(any(expected in error for error in results[title]), f"{title} did not report {expected!r}: {results[title]}")
        self.assertEqual([error for error in results[title] if "; " not in error], [], "an error names no fix")
        others = {name: errors for name, errors in results.items() if name != title and name not in also and errors}
        self.assertEqual(others, {}, "a single planted mistake failed other checks too")

    def relink(self, old, new):
        for page in [self.root / "README.md", *self.root.glob("docs/**/*.md"), *self.root.glob("skills/**/*.md")]:
            text = page.read_text()
            page.write_text(text.replace(f"skills/{old}/", f"skills/{new}/").replace(f"../{old}/", f"../{new}/"))

    def test_repo_passes(self):
        self.assertEqual({name: errors for name, errors in check.run(self.root).items() if errors}, {})

    def router_md(self):
        return self.skill_md(check.ROUTER)

    def rename_skill(self, old, new):
        (self.root / "skills" / old).rename(self.root / "skills" / new)
        self.sub(self.skill_md(new), rf"^name: {re.escape(old)}$", f"name: {new}")
        self.relink(old, new)

    def test_renamed_skill_passes(self):
        self.rename_skill(self.skill, "renamed-skill")
        self.assertEqual({name: errors for name, errors in check.run(self.root).items() if errors}, {})

    def add_skill(self, name, readme_row=True):
        shutil.copytree(self.root / "skills" / self.skill, self.root / "skills" / name)
        self.sub(self.skill_md(name), rf"^name: {re.escape(self.skill)}$", f"name: {name}")
        if readme_row:
            self.sub("README.md", r"^(\| Skill \| Use it to \|\n\| --- \| --- \|\n)", rf"\1| [{name}](skills/{name}/SKILL.md) | Test |\n")

    def test_added_skill_passes(self):
        self.add_skill("added-skill")
        with open(self.root / self.router_md(), "a") as router:
            router.write("\nUse [added-skill](../added-skill/SKILL.md) for tests.\n")
        self.assertEqual({name: errors for name, errors in check.run(self.root).items() if errors}, {})

    def test_skill_missing_from_router(self):
        self.add_skill("added-skill")
        self.assert_fails("ask-z maps every skill", "never links skills/added-skill/SKILL.md")

    def test_skill_missing_from_readme(self):
        self.add_skill("added-skill", readme_row=False)
        with open(self.root / self.router_md(), "a") as router:
            router.write("\nUse [added-skill](../added-skill/SKILL.md) for tests.\n")
        self.assert_fails("README lists every skill", "no row that links skills/added-skill/SKILL.md")

    def test_long_dash_in_skill(self):
        path = self.root / self.skill_md()
        path.write_text(path.read_text() + "\nKeep it short \u2014 always.\n")
        self.assert_fails("prose has no long dashes", f"{self.skill_md()}:")

    def test_en_dash_in_codex_metadata(self):
        path = self.root / "skills" / self.need_user_skill() / "agents/openai.yaml"
        path.write_text(path.read_text().replace('short_description: "', 'short_description: "\u2013 ', 1))
        self.assert_fails("prose has no long dashes", "openai.yaml:")

    def test_long_rule(self):
        path = self.root / "rules/writing.md"
        path.write_text(path.read_text() + "- Write plainly.\n" * 100)
        self.assert_fails("rules stay short", "rules/writing.md:")

    def test_user_skill_without_flags_hears_both_fixes(self):
        skill = self.need_user_skill()
        self.replace(self.skill_md(skill), "disable-model-invocation: true\n", "")
        (self.root / "skills" / skill / "agents/openai.yaml").unlink()
        self.assert_fails("model-invoked skills say when they apply", "set disable-model-invocation: true")

    def test_router_names_skill_without_link(self):
        path = self.root / self.router_md()
        text = path.read_text()
        self.assertIn(f"](../{self.skill}/SKILL.md)", text)
        path.write_text(re.sub(rf"\[([^\]]*)\]\(\.\./{re.escape(self.skill)}/SKILL\.md\)", r"\1", text))
        self.assert_fails("ask-z maps every skill", f"never links skills/{self.skill}/SKILL.md")

    def test_router_links_missing_skill(self):
        with open(self.root / self.router_md(), "a") as router:
            router.write("\nUse [gone](../gone/SKILL.md) for tests.\n")
        self.assert_fails("links point at files that exist", "skills/ask-z/SKILL.md: links ../gone/SKILL.md, which does not exist")

    def test_router_missing(self):
        shutil.rmtree(self.root / "skills" / check.ROUTER)
        self.assert_fails("ask-z maps every skill", f"skills/{check.ROUTER}/SKILL.md: missing", also=("links point at files that exist",))

    def test_agent_names_missing_skill(self):
        self.sub(self.need_agent(), check.SKILL_PATH.pattern, "skills/gone/SKILL.md")
        self.assert_fails("agents follow a skill", "names skills/gone/SKILL.md, which does not exist")

    def test_agent_names_no_skill(self):
        path = self.root / self.need_agent()
        path.write_text(check.SKILL_PATH.sub("the skill file", path.read_text()))
        self.assert_fails("agents follow a skill", "names no skills/<name>/SKILL.md")

    def test_agent_name_mismatch(self):
        self.sub(self.need_agent(), r"^name: .*$", "name: renamed-agent")
        self.assert_fails("agents follow a skill", "does not match the file name")

    def test_agent_missing_description(self):
        self.sub(self.need_agent(), r"^description:.*\n", "")
        self.assert_fails("agents follow a skill", "description must be a non-empty string")

    def test_cursor_name_not_kebab_case(self):
        self.edit_json(".cursor-plugin/plugin.json", lambda m: m.update(name="ZStack"))
        self.edit_json(".claude-plugin/plugin.json", lambda m: m.update(name="ZStack"))
        results = check.run(self.root)
        self.assertTrue(any("does not match" in e for e in results["Cursor manifest matches the Cursor plugin schema"]))

    def test_cursor_unknown_field(self):
        self.edit_json(".cursor-plugin/plugin.json", lambda m: m.update(verison="0.1.0"))
        self.assert_fails("Cursor manifest matches the Cursor plugin schema", "unknown field verison")

    def test_manifest_versions_disagree(self):
        self.edit_json(".claude-plugin/plugin.json", lambda m: m.update(version=m["version"] + "-other"))
        self.assert_fails("Cursor and Claude Code manifests agree", "disagree on version")

    def test_marketplace_source_missing(self):
        self.edit_json(".claude-plugin/marketplace.json", lambda m: m["plugins"][0].update(source="./plugins/zstack"))
        self.assert_fails("marketplace.json points at a plugin", "has no .claude-plugin/plugin.json")

    def test_marketplace_name_mismatch(self):
        self.edit_json(".claude-plugin/marketplace.json", lambda m: m["plugins"][0].update(name="zstak"))
        self.assert_fails("marketplace.json points at a plugin", "does not match manifest name")

    def test_skill_folder_renamed(self):
        (self.root / "skills" / self.skill).rename(self.root / "skills" / f"{self.skill}-renamed")
        self.relink(self.skill, f"{self.skill}-renamed")
        self.assert_fails("skills have a name and a description", "does not match the folder")

    def test_skill_missing_description(self):
        self.sub(self.skill_md(), r"^description:.*\n", "")
        self.assert_fails("skills have a name and a description", "description must be a non-empty string")

    def test_cursor_manifest_null(self):
        (self.root / ".cursor-plugin/plugin.json").write_text("null")
        self.assert_fails("Cursor manifest matches the Cursor plugin schema", "must be a JSON object, not null")

    def test_claude_manifest_array(self):
        (self.root / ".claude-plugin/plugin.json").write_text("[]")
        self.assert_fails("Cursor and Claude Code manifests agree", "must be a JSON object, not list")

    def test_marketplace_string(self):
        (self.root / ".claude-plugin/marketplace.json").write_text('"zyaoj"')
        self.assert_fails("marketplace.json points at a plugin", "must be a JSON object, not str")

    def test_marketplace_entry_not_object(self):
        self.edit_json(".claude-plugin/marketplace.json", lambda m: m.update(plugins=["zstack"]))
        self.assert_fails("marketplace.json points at a plugin", "plugins[0] must be an object")

    def test_frontmatter_list(self):
        path = self.root / self.skill_md()
        body = path.read_text().split("---\n", 2)[2]
        path.write_text(f"---\n- {self.skill}\n---\n" + body)
        self.assert_fails("skills have a name and a description", "must be a YAML mapping, not list")

    def test_description_not_string(self):
        self.sub(self.skill_md(), r"^description: (.*)$", r"description:\n  - \1")
        self.assert_fails("skills have a name and a description", "description must be a non-empty string")

    def test_user_only_flag_yes(self):
        self.replace(self.skill_md(self.need_user_skill()), "disable-model-invocation: true", "disable-model-invocation: yes")
        self.assert_fails("skills have a name and a description", "disable-model-invocation must be true or false")

    def test_codex_metadata_scalar(self):
        (self.root / "skills" / self.need_user_skill() / "agents/openai.yaml").write_text("hidden\n")
        self.assert_fails("user-invoked setting agrees across tools", "must be a YAML mapping, not str")

    def test_codex_policy_no(self):
        self.replace(f"skills/{self.need_user_skill()}/agents/openai.yaml", "allow_implicit_invocation: false", "allow_implicit_invocation: no")
        self.assert_fails("user-invoked setting agrees across tools", "allow_implicit_invocation must be true or false")

    def test_readme_missing_claude_plugin_install(self):
        self.replace("README.md", "claude plugin install zstack@zyaoj\n", "")
        self.assert_fails("README installs every tool from one path", "no Claude Code `claude plugin install zstack@zyaoj`")

    def test_readme_missing_codex_plugin_add_in_install(self):
        path = self.root / "README.md"
        text = path.read_text()
        self.assertEqual(text.count("codex plugin add zstack@zyaoj\n"), 1, "fixture expects the command once, in Install")
        elsewhere = "\n## Elsewhere\n\n```bash\ncodex plugin add zstack@zyaoj\n```\n"
        path.write_text(text.replace("codex plugin add zstack@zyaoj\n", "", 1) + elsewhere)
        self.assert_fails("README installs every tool from one path", "no Codex `codex plugin add zstack@zyaoj`")

    def test_codex_policy_deleted(self):
        (self.root / "skills" / self.need_user_skill() / "agents/openai.yaml").unlink()
        self.assert_fails("user-invoked setting agrees across tools", "needs policy.allow_implicit_invocation: false")

    def test_codex_policy_without_user_only_flag(self):
        self.replace(self.skill_md(self.need_user_skill()), "disable-model-invocation: true\n", "")
        self.assert_fails("user-invoked setting agrees across tools", "hides it from Codex")

    def test_model_skill_without_trigger(self):
        self.sub(self.skill_md(self.need_model_skill()), r"^description: Use when ", "description: Always ")
        self.assert_fails("model-invoked skills say when they apply", "must start with 'Use when '")

    def test_model_skill_hidden_from_codex(self):
        skill = self.need_model_skill()
        (self.root / "skills" / skill / "agents").mkdir(exist_ok=True)
        (self.root / "skills" / skill / "agents/openai.yaml").write_text("policy:\n  allow_implicit_invocation: false\n")
        self.assert_fails("user-invoked setting agrees across tools", "hides it from Codex")

    def test_rule_not_always_on(self):
        self.replace("rules/writing.md", "alwaysApply: true", "alwaysApply: false")
        self.assert_fails("rules reach every tool", "alwaysApply: true")

    def test_rule_without_hook(self):
        shutil.copy(self.root / "rules/writing.md", self.root / "rules/other.md")
        self.assert_fails("rules reach every tool", "rules/other.md: no SessionStart hook")

    def test_rule_renamed(self):
        (self.root / "rules/writing.md").rename(self.root / "rules/style.md")
        self.assert_fails("rules reach every tool", "prints rules/writing.md, which does not exist", also=("links point at files that exist",))

    def test_inline_hooks(self):
        hooks = json.loads((self.root / "hooks/session-start.json").read_text())
        self.edit_json(".claude-plugin/plugin.json", lambda m: m.update(hooks=hooks))
        self.assert_fails("rules reach every tool", "hooks must name hooks files")

    def test_cursor_hooks_print_rule(self):
        self.edit_json(".cursor-plugin/plugin.json", lambda m: m.update(hooks="./hooks/session-start.json"))
        self.assert_fails("rules reach every tool", "Cursor loads rules/ itself")

    def test_hooks_file_missing(self):
        (self.root / "hooks/session-start.json").unlink()
        self.assert_fails("rules reach every tool", "hooks/session-start.json: missing")

    def test_link_to_missing_file(self):
        self.replace("skills/zstack-mode/bug-fix.md", "../prove-it/SKILL.md", "../proveit/SKILL.md")
        self.assert_fails("links point at files that exist", "links ../proveit/SKILL.md, which does not exist")

    def test_links_in_code_and_placeholders_pass(self):
        path = self.root / "skills/restate/SKILL.md"
        path.write_text(path.read_text() + "\n```markdown\n[gone](../gone/SKILL.md)\n```\n\nSee `[gone](gone.md)` and [a link](<link>).\n")
        self.assertEqual({name: errors for name, errors in check.run(self.root).items() if errors}, {})

    def test_version_left_alone(self):
        self.assertEqual(check.version_errors({"version": "0.20.0"}, {"version": "0.20.0"}), [])

    def test_version_raised_in_pull_request(self):
        errors = check.version_errors({"version": "0.21.0"}, {"version": "0.20.0"})
        self.assertTrue(any("CI raises it after the merge" in error for error in errors), errors)

    def test_bump_raises_minor_in_both_manifests(self):
        major, minor, _ = json.loads((self.root / ".claude-plugin/plugin.json").read_text())["version"].split(".")
        new = bump.bump(self.root)
        self.assertEqual(new, f"{major}.{int(minor) + 1}.0")
        for rel in bump.MANIFESTS:
            self.assertEqual(json.loads((self.root / rel).read_text())["version"], new)
        self.assertEqual({name: errors for name, errors in check.run(self.root).items() if errors}, {})

    def test_symlink_in_repo(self):
        os.symlink("../README.md", self.root / "skills/README.md")
        self.assert_fails("no symlinks in the repo", "Codex drops symlinks")

    def test_readme_symlink_install(self):
        self.replace("README.md", "gh repo clone zyaoj/zstack ~/.cursor/plugins/local/zstack", "gh repo clone zyaoj/zstack ~/.cursor/plugins/local/zstack\nln -s ~/code/zstack ~/.cursor/plugins/local/zstack")
        self.assert_fails("README installs every tool from one path", "makes a symlink")

    def test_readme_clones_elsewhere(self):
        self.replace("README.md", "gh repo clone zyaoj/zstack ~/.cursor/plugins/local/zstack", "gh repo clone zyaoj/zstack ~/code/zstack")
        self.assert_fails("README installs every tool from one path", "clones to ~/code/zstack")

    def test_readme_codex_uses_other_path(self):
        self.replace("README.md", "codex plugin marketplace add ~/.cursor/plugins/local/zstack", "codex plugin marketplace add ~/code/zstack")
        self.assert_fails("README installs every tool from one path", "adds ~/code/zstack")

    def test_readme_missing_claude_install(self):
        self.replace("README.md", "claude plugin marketplace add ~/.cursor/plugins/local/zstack\n", "")
        self.assert_fails("README installs every tool from one path", "no Claude Code marketplace add")


def is_fail(node):
    return isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "fail"


def error_items(node):
    if isinstance(node, ast.IfExp):
        return error_items(node.body) + error_items(node.orelse)
    if isinstance(node, ast.List):
        return node.elts
    if isinstance(node, ast.ListComp):
        return [node.elt]
    return []


class ErrorShapeTest(unittest.TestCase):
    """Each check error goes through fail(where, problem, fix), so no error leaves the reader without a fix."""

    def test_every_error_names_a_fix(self):
        tree = ast.parse(Path(check.__file__).read_text())
        bare = []
        for function in (n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)):
            for node in ast.walk(function):
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "append" and getattr(node.func.value, "id", None) == "errors":
                    items = node.args
                elif isinstance(node, ast.AugAssign) and getattr(node.target, "id", None) == "errors":
                    items = error_items(node.value)
                elif isinstance(node, ast.Return) and function.name.startswith("check_") or isinstance(node, ast.Return) and function.name.endswith("_errors"):
                    items = error_items(node.value)
                else:
                    continue
                bare += [f"check.py:{item.lineno}" for item in items if not is_fail(item)]
        self.assertEqual(bare, [], "build each error with fail(where, problem, fix)")

    def test_every_fail_has_a_fix(self):
        tree = ast.parse(Path(check.__file__).read_text())
        empty = [
            f"check.py:{node.lineno}"
            for node in ast.walk(tree)
            if is_fail(node) and (len(node.args) != 3 or isinstance(node.args[2], ast.Constant) and not str(node.args[2].value).strip())
        ]
        self.assertEqual(empty, [], "give each fail() a fix as its third argument")


if __name__ == "__main__":
    unittest.main()
