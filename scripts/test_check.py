import json
import os
import re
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
        self.skill = sorted(p.name for p in (self.root / "skills").iterdir() if p.is_dir())[0]
        user_only = sorted(p.parent.parent.name for p in (self.root / "skills").glob("*/agents/openai.yaml"))
        self.user_skill = user_only[0] if user_only else None

    def need_user_skill(self):
        if self.user_skill is None:
            self.skipTest("needs a user-invoked skill with agents/openai.yaml")
        return self.user_skill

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

    def assert_fails(self, title, expected):
        results = check.run(self.root)
        self.assertTrue(any(expected in error for error in results[title]), f"{title} did not report {expected!r}: {results[title]}")
        others = {name: errors for name, errors in results.items() if name != title and errors}
        self.assertEqual(others, {}, "a single planted mistake failed other checks too")

    def test_repo_passes(self):
        self.assertEqual({name: errors for name, errors in check.run(self.root).items() if errors}, {})

    def rename_skill(self, old, new):
        (self.root / "skills" / old).rename(self.root / "skills" / new)
        self.sub(self.skill_md(new), rf"^name: {re.escape(old)}$", f"name: {new}")
        self.rename_docs(old, new)

    def rename_docs(self, old, new):
        (self.root / "docs/skills" / f"{old}.md").rename(self.root / "docs/skills" / f"{new}.md")
        for page in (self.root / "docs").rglob("*.md"):
            page.write_text(re.sub(rf"(?<![\w-]){re.escape(old)}(?![\w-])", new, page.read_text()))

    def page(self, skill=None):
        return f"docs/skills/{skill or self.skill}.md"

    def test_renamed_skill_passes(self):
        self.rename_skill(self.skill, "renamed-skill")
        self.assertEqual({name: errors for name, errors in check.run(self.root).items() if errors}, {})

    def test_added_skill_passes(self):
        shutil.copytree(self.root / "skills" / self.skill, self.root / "skills/added-skill")
        self.sub(self.skill_md("added-skill"), rf"^name: {re.escape(self.skill)}$", "name: added-skill")
        shutil.copy(self.root / self.page(), self.root / self.page("added-skill"))
        self.sub(self.page("added-skill"), r"^## Builds on\n[\s\S]*", "## Builds on\n\nNone.\n")
        self.sub("docs/README.md", r"^## Skill graph", "- [added-skill](skills/added-skill.md)\n\n## Skill graph")
        self.sub("docs/README.md", r"^(graph|flowchart) (\w+)$", r"\g<0>\n  added-skill")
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
        self.rename_docs(self.skill, f"{self.skill}-renamed")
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
        self.assertIn("codex plugin add zstack@zyaoj", (self.root / "docs/manage.md").read_text(), "fixture expects the command outside Install too")
        self.replace("README.md", "codex plugin add zstack@zyaoj\n", "")
        self.assert_fails("README installs every tool from one path", "no Codex `codex plugin add zstack@zyaoj`")

    def test_codex_policy_deleted(self):
        (self.root / "skills" / self.need_user_skill() / "agents/openai.yaml").unlink()
        self.assert_fails("user-invoked setting agrees across tools", "needs policy.allow_implicit_invocation: false")

    def test_codex_policy_without_user_only_flag(self):
        self.replace(self.skill_md(self.need_user_skill()), "disable-model-invocation: true\n", "")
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

    def test_docs_ln_s(self):
        self.replace("docs/manage.md", "git -C ~/.cursor/plugins/local/zstack pull", "git -C ~/.cursor/plugins/local/zstack pull\n\tln -s ~/code/zstack ~/.cursor/plugins/local/zstack")
        self.assert_fails("README installs every tool from one path", "docs/manage.md: `ln -s")

    def test_skill_without_page(self):
        (self.root / self.page()).unlink()
        self.sub("docs/README.md", rf"^.*\(skills/{re.escape(self.skill)}\.md\).*\n", "")
        for page in (self.root / "docs").rglob("*.md"):
            page.write_text(page.read_text().replace(f"(skills/{self.skill}.md)", "(README.md)"))
        self.assert_fails("docs stay linked", f"skills/{self.skill}: no page at docs/skills/{self.skill}.md")

    def test_page_without_skill(self):
        (self.root / self.page("ghost")).write_text("# ghost\n\n[zstack docs](../README.md)\n\n## Builds on\n\nNone.\n")
        self.assert_fails("docs stay linked", "docs/skills/ghost.md: no skill at skills/ghost/")

    def test_home_misses_skill_page(self):
        self.sub("docs/README.md", rf"^\|.*\(skills/{re.escape(self.skill)}\.md\).*\n", "")
        self.assert_fails("docs stay linked", f"docs/README.md: no link to docs/skills/{self.skill}.md")

    def test_page_misses_backlink(self):
        self.replace(self.page(), "[zstack docs](../README.md)\n", "")
        self.assert_fails("docs stay linked", f"{self.page()}: no link back to docs/README.md")

    def test_readme_misses_docs_link(self):
        self.sub("README.md", r"\[([^\]]*)\]\(docs/README\.md\)", r"\1")
        self.assert_fails("docs stay linked", "README.md: no link to docs/README.md")

    def test_broken_link(self):
        self.replace("docs/manage.md", "Next: [Add to zstack](contribute.md).", "Next: [Add to zstack](contribut.md).")
        self.assert_fails("docs stay linked", "link contribut.md goes to a file that does not exist")

    def test_graph_misses_skill(self):
        path = self.root / "docs/README.md"
        node = re.compile(rf"(?<![\w-]){re.escape(self.skill)}(?![\w-])")
        kept = [line for line in path.read_text().splitlines(keepends=True) if not (line.startswith("  ") and node.search(line))]
        self.assertNotEqual("".join(kept), path.read_text(), "fixture expects the skill in the graph")
        path.write_text("".join(kept))
        self.assert_fails("docs stay linked", f"skill graph has no node for {self.skill}")

    def test_graph_names_unknown_skill(self):
        self.sub("docs/README.md", r"^(graph|flowchart) (\w+)$", r"\g<0>\n  ghost")
        self.assert_fails("docs stay linked", "skill graph node ghost is not a skill")

    def test_builds_on_disagrees_with_graph(self):
        self.sub(self.page(), r"^## Builds on\s*\n\s*\n.*$", f"## Builds on\n\n- [{self.skill}]({self.skill}.md)")
        self.assert_fails("docs stay linked", f"{self.page()}: Builds on lists")


if __name__ == "__main__":
    unittest.main()
