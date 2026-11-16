import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path

import check

REPO = Path(__file__).resolve().parent.parent


class CheckTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "zstack"
        shutil.copytree(REPO, self.root, ignore=shutil.ignore_patterns(".git", "__pycache__"))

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

    def assert_fails(self, title, expected):
        results = check.run(self.root)
        self.assertTrue(any(expected in error for error in results[title]), f"{title} did not report {expected!r}: {results[title]}")
        others = {name: errors for name, errors in results.items() if name != title and errors}
        self.assertEqual(others, {}, "a single planted mistake failed other checks too")

    def test_repo_passes(self):
        self.assertEqual({name: errors for name, errors in check.run(self.root).items() if errors}, {})

    def test_cursor_name_not_kebab_case(self):
        self.edit_json(".cursor-plugin/plugin.json", lambda m: m.update(name="ZStack"))
        self.edit_json(".claude-plugin/plugin.json", lambda m: m.update(name="ZStack"))
        results = check.run(self.root)
        self.assertTrue(any("does not match" in e for e in results["Cursor manifest matches the Cursor plugin schema"]))

    def test_cursor_unknown_field(self):
        self.edit_json(".cursor-plugin/plugin.json", lambda m: m.update(verison="0.1.0"))
        self.assert_fails("Cursor manifest matches the Cursor plugin schema", "unknown field verison")

    def test_manifest_versions_disagree(self):
        self.edit_json(".claude-plugin/plugin.json", lambda m: m.update(version="0.2.0"))
        self.assert_fails("Cursor and Claude Code manifests agree", "disagree on version")

    def test_marketplace_source_missing(self):
        self.edit_json(".claude-plugin/marketplace.json", lambda m: m["plugins"][0].update(source="./plugins/zstack"))
        self.assert_fails("marketplace.json points at a plugin", "has no .claude-plugin/plugin.json")

    def test_marketplace_name_mismatch(self):
        self.edit_json(".claude-plugin/marketplace.json", lambda m: m["plugins"][0].update(name="zstak"))
        self.assert_fails("marketplace.json points at a plugin", "does not match manifest name")

    def test_skill_folder_renamed(self):
        (self.root / "skills/restate").rename(self.root / "skills/restat")
        self.assert_fails("skills have a name and a description", "does not match the folder")

    def test_skill_missing_description(self):
        self.replace("skills/restate/SKILL.md", "description: Restate the goal in your own words before any work starts.\n", "")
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
        path = self.root / "skills/restate/SKILL.md"
        body = path.read_text().split("---\n", 2)[2]
        path.write_text("---\n- restate\n---\n" + body)
        self.assert_fails("skills have a name and a description", "must be a YAML mapping, not list")

    def test_description_not_string(self):
        self.replace("skills/restate/SKILL.md", "description: Restate", "description:\n  - Restate")
        self.assert_fails("skills have a name and a description", "description must be a non-empty string")

    def test_user_only_flag_yes(self):
        self.replace("skills/restate/SKILL.md", "disable-model-invocation: true", "disable-model-invocation: yes")
        self.assert_fails("skills have a name and a description", "disable-model-invocation must be true or false")

    def test_codex_metadata_scalar(self):
        (self.root / "skills/restate/agents/openai.yaml").write_text("restate\n")
        self.assert_fails("user-invoked setting agrees across tools", "must be a YAML mapping, not str")

    def test_codex_policy_no(self):
        self.replace("skills/restate/agents/openai.yaml", "allow_implicit_invocation: false", "allow_implicit_invocation: no")
        self.assert_fails("user-invoked setting agrees across tools", "allow_implicit_invocation must be true or false")

    def test_readme_missing_claude_plugin_install(self):
        self.replace("README.md", "claude plugin install zstack@zyaoj\n", "")
        self.assert_fails("README installs every tool from one path", "no Claude Code `claude plugin install zstack@zyaoj`")

    def test_readme_missing_codex_plugin_add_in_install(self):
        path = self.root / "README.md"
        text = path.read_text()
        self.assertGreater(text.count("codex plugin add zstack@zyaoj\n"), 1, "fixture expects the command in Install and in Update")
        path.write_text(text.replace("codex plugin add zstack@zyaoj\n", "", 1))
        self.assert_fails("README installs every tool from one path", "no Codex `codex plugin add zstack@zyaoj`")

    def test_codex_policy_deleted(self):
        (self.root / "skills/restate/agents/openai.yaml").unlink()
        self.assert_fails("user-invoked setting agrees across tools", "needs policy.allow_implicit_invocation: false")

    def test_codex_policy_without_user_only_flag(self):
        self.replace("skills/restate/SKILL.md", "disable-model-invocation: true\n", "")
        self.assert_fails("user-invoked setting agrees across tools", "hides it from Codex")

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


if __name__ == "__main__":
    unittest.main()
