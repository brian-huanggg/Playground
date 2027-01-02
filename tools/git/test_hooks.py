import subprocess
import unittest
from pathlib import Path
from tempfile import NamedTemporaryFile

HERE = Path(__file__).parent
ZERO = "0" * 40
SHA = "1" * 40


def run(script, *args, stdin=""):
    return subprocess.run(
        [str(HERE / script), *args], input=stdin, text=True, capture_output=True
    ).returncode


class BranchNameTests(unittest.TestCase):
    def test_names(self):
        for name in ("main", "feat/order-cancel", "agent/x-1", "codex/scaffold",
                     "release-please--branches--main", "dependabot/npm_and_yarn/a-1.0"):
            with self.subTest(name):
                self.assertEqual(run("check_branch_name.sh", name), 0)
        for name in ("feature/x", "feat/", "feat/Order", "fix", "wip"):
            with self.subTest(name):
                self.assertEqual(run("check_branch_name.sh", name), 1)

    def test_pre_push(self):
        def push(local_sha, remote_ref):
            line = f"refs/heads/x {local_sha} {remote_ref} {ZERO}\n"
            return run("check_branch_name.sh", "--pre-push", stdin=line)

        self.assertEqual(push(SHA, "refs/heads/feat/x"), 0)
        self.assertEqual(push(SHA, "refs/heads/wip"), 1)
        self.assertEqual(push(SHA, "refs/heads/main"), 1)
        self.assertEqual(push(SHA, "refs/tags/v1"), 0)
        self.assertEqual(push(ZERO, "refs/heads/wip"), 0)


class CommitMessageTests(unittest.TestCase):
    def check_file(self, message):
        with NamedTemporaryFile("w", suffix=".txt") as file:
            file.write(message)
            file.flush()
            return run("check_commit_message.sh", file.name)

    def test_messages(self):
        self.assertEqual(self.check_file("# comment\n\nfeat(ordering)!: drop v1\n\nbody\n"), 0)
        self.assertEqual(self.check_file("Merge branch 'main'\n"), 0)
        self.assertEqual(self.check_file("fixup! feat: x\n"), 0)
        self.assertEqual(self.check_file("Add a thing\n"), 1)
        self.assertEqual(self.check_file(""), 1)

    def test_titles(self):
        title = lambda text: run("check_commit_message.sh", "--title", text)
        self.assertEqual(title("chore: release main"), 0)
        self.assertEqual(title("fixup! feat: x"), 1)
        self.assertEqual(title("feat:missing space"), 1)
        self.assertEqual(title("feat: " + "x" * 100), 1)


if __name__ == "__main__":
    unittest.main()
