import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))

from affected import affected  # noqa: E402
from check_boundaries import GO_MODULE, violations  # noqa: E402


class BoundaryTest(unittest.TestCase):
    def check(self, files: dict[str, str]) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            for name, text in files.items():
                path = Path(tmp, name)
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text)
            return violations(Path(tmp))

    def test_go_service_importing_service(self):
        source = f'package main\n\nimport (\n\tx "{GO_MODULE}domains/b/services/two/pkg"\n)\n'
        self.assertEqual(len(self.check({"domains/a/services/one/main.go": source})), 1)

    def test_python_lib_importing_service(self):
        self.assertEqual(len(self.check({
            "domains/a/services/one/src/one/__init__.py": "",
            "libs/python/util.py": "from one import thing\n",
        })), 1)

    def test_ts_relative_import_of_another_service(self):
        source = 'import x from "../../other/src/x.ts";\n'
        self.assertEqual(len(self.check({"apps/one/src/a.ts": source})), 1)

    def test_shared_lib_may_not_import_contracts(self):
        source = f'package lib\n\nimport "{GO_MODULE}contracts/gen/order"\n'
        self.assertEqual(len(self.check({"libs/go/x/x.go": source})), 1)

    def test_ts_comments_are_not_imports(self):
        target = '"../../other/src/x.ts"'
        comments = f"// import x from {target};\n/* import y from {target}; */\n"
        self.assertEqual(self.check({"apps/one/src/a.ts": comments}), [])
        after_url = f'const u = "http://h"; import x from {target};\n'
        self.assertEqual(len(self.check({"apps/one/src/a.ts": after_url})), 1)

    def test_domain_lib_is_private_to_its_domain(self):
        source = f'package main\n\nimport "{GO_MODULE}domains/a/libs/money"\n'
        self.assertEqual(self.check({"domains/a/services/one/main.go": source}), [])
        self.assertEqual(len(self.check({"domains/b/services/two/main.go": source})), 1)


class AffectedTest(unittest.TestCase):
    graph = {"apps/web": ["contracts/openapi"], "domains/a/services/one": ["libs/go/x"]}

    def test_follows_dependencies(self):
        self.assertEqual(affected(["libs/go/x/a.go"], self.graph), ["domains/a/services/one"])
        self.assertEqual(affected(["docs/a.md"], self.graph), [])
        self.assertEqual(affected(["tools/repo.py"], self.graph), sorted(self.graph))


if __name__ == "__main__":
    unittest.main()
