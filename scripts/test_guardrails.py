import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "hooks/git-guardrails.sh"
GIT_ENV = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}


class GuardrailsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name)
        for args in (["init", "-q", "-b", "work"], ["commit", "-q", "--allow-empty", "-m", "start"]):
            subprocess.run(["git", *args], cwd=self.repo, env=GIT_ENV, check=True)

    def tearDown(self):
        self.tmp.cleanup()

    def run_hook(self, command, payload=None):
        stdin = json.dumps(payload or {"tool_name": "Bash", "tool_input": {"command": command}})
        return subprocess.run(["sh", str(SCRIPT)], input=stdin, cwd=self.repo, env=GIT_ENV, capture_output=True, text=True)

    def assert_allowed(self, command):
        result = self.run_hook(command)
        self.assertEqual(result.returncode, 0, f"{command!r} was blocked: {result.stderr}")

    def assert_blocked(self, command, reason):
        result = self.run_hook(command)
        self.assertEqual(result.returncode, 2, f"{command!r} was allowed")
        self.assertIn(reason, result.stderr)

    def dirty(self):
        (self.repo / "notes.txt").write_text("unsaved work\n")

    def test_branch_pushes_pass(self):
        for command in ("git push -u origin cursor/fix-f334", "git push --force-with-lease origin cursor/fix", "git push origin feature-main-fix", "echo main && git push -u origin feature"):
            self.assert_allowed(command)

    def test_push_to_main_blocked(self):
        for command in ("git push origin main", "git push origin HEAD:main", "git push origin :master", "git -C ../app push origin main"):
            self.assert_blocked(command, "pushes to main or master")

    def test_force_push_without_lease_blocked(self):
        for command in ("git push --force origin feature", "git push -f origin feature", "git push -uf origin feature", "git push origin +feature"):
            self.assert_blocked(command, "force-pushes without a lease")

    def test_push_from_main_blocked(self):
        subprocess.run(["git", "checkout", "-q", "-b", "main"], cwd=self.repo, check=True)
        self.assert_blocked("git push", "The current branch is main")

    def test_clean_tree_allows_reset(self):
        self.assert_allowed("git reset --hard origin/work")

    def test_dirty_tree_blocks_discards(self):
        self.dirty()
        for command in ("git reset --hard origin/work", "git clean -fd", "git checkout -- notes.txt", "git checkout .", "git restore ."):
            self.assert_blocked(command, "throws away uncommitted changes")

    def test_dirty_tree_allows_saving_work(self):
        self.dirty()
        for command in ("git add notes.txt", "git commit -am wip", "git stash", "git checkout -b next", "git restore --staged notes.txt"):
            self.assert_allowed(command)

    def test_clean_with_ignored_files_blocked(self):
        self.assert_blocked("git clean -fdx", "deletes ignored files")

    def branch_with_commit(self, name):
        for args in (["checkout", "-q", "-b", name], ["commit", "-q", "--allow-empty", "-m", "only here"], ["checkout", "-q", "work"]):
            subprocess.run(["git", *args], cwd=self.repo, env=GIT_ENV, check=True)

    def test_delete_of_branch_with_unsaved_commits_blocked(self):
        self.branch_with_commit("cursor/idea")
        for command in ("git branch -D cursor/idea", "git branch -D other cursor/idea", "git branch --delete --force cursor/idea"):
            self.assert_blocked(command, "holds commits that are on no other branch and no remote")

    def test_delete_of_merged_branch_allowed(self):
        self.branch_with_commit("cursor/idea")
        self.assert_allowed("git branch -d cursor/idea")
        subprocess.run(["git", "merge", "-q", "cursor/idea"], cwd=self.repo, env=GIT_ENV, check=True)
        self.assert_allowed("git branch -D cursor/idea")

    def test_delete_of_pushed_branch_allowed(self):
        self.branch_with_commit("cursor/idea")
        with tempfile.TemporaryDirectory() as remote:
            subprocess.run(["git", "init", "-q", "--bare", remote], check=True)
            for args in (["remote", "add", "origin", remote], ["push", "-q", "origin", "cursor/idea"]):
                subprocess.run(["git", *args], cwd=self.repo, env=GIT_ENV, check=True)
            self.assert_allowed("git branch -D cursor/idea")

    def test_delete_of_another_branch_allowed(self):
        self.branch_with_commit("cursor/idea")
        subprocess.run(["git", "branch", "cursor/idea-copy", "work"], cwd=self.repo, env=GIT_ENV, check=True)
        self.assert_allowed("git branch -D cursor/idea-copy")

    def test_cursor_payload_blocked(self):
        result = self.run_hook(None, {"command": "git push origin main", "cwd": str(self.repo)})
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
