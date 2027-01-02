import unittest
from contextlib import chdir
from pathlib import Path
from tempfile import TemporaryDirectory

import check

BAZEL_VERSION = Path(".bazelversion").read_text()


class ArchitectureTests(unittest.TestCase):
    def setUp(self):
        directory = self.enterContext(TemporaryDirectory())
        self.enterContext(chdir(directory))
        self.context = Path("domains/commerce/ordering")
        self.context.mkdir(parents=True)
        Path(".github").mkdir()
        self.owners = Path(".github/CODEOWNERS")
        self.owners.write_text(f"/{self.context}/ @team\n")
        self.metadata = self.context / "context.yaml"
        self.metadata.write_text(
            "domain: commerce\nname: ordering\nowner: team\nlifecycle: active\n"
            "primary_language: go\nworkloads: []\n"
        )

    def test_review_owner(self):
        self.assertEqual(list(check.metadata_errors()), [])
        self.owners.write_text("* @other\n")
        self.assertIn("CODEOWNERS", next(check.metadata_errors()))

    def test_missing_workload(self):
        (self.context / "workloads/api").mkdir(parents=True)
        self.assertIn("workloads", next(check.metadata_errors()))

    def test_invalid_metadata(self):
        self.metadata.write_text("domain: commerce\n")
        self.assertIn("required", next(check.metadata_errors()))

    def test_indirect_dependency_on_another_context(self):
        Path(".bazelversion").write_text(BAZEL_VERSION)
        Path(".bazelrc").write_text("startup --batch\n")
        Path("MODULE.bazel").write_text('module(name = "fixture")\n')
        for folder, src in (
            ("domains/commerce/catalog", "item.txt"),
            ("bridge", "//domains/commerce/catalog:data"),
            (self.context, "//bridge:data"),
        ):
            path = Path(folder)
            path.mkdir(parents=True, exist_ok=True)
            (path / "BUILD.bazel").write_text(
                f'filegroup(name = "data", srcs = ["{src}"], visibility = ["//visibility:public"])\n'
            )
        rules = dict(check.dependency_rules())
        found = check.forbidden_deps(str(self.context), rules[str(self.context)])
        self.assertIn("//domains/commerce/catalog:data", found)
