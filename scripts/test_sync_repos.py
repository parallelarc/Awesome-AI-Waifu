import io
import os
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError

import sync_repos as sync


URL = "https://github.com/Org/Repo"
LINE = f"- [Example]({URL}) - Description"
DATA = {"stargazers_count": 52399, "archived": False}


class EntryTests(unittest.TestCase):
    def test_format_stars(self):
        for count, expected in [
            (0, "~0"), (999, "~999"), (1000, "~1k"), (1050, "~1.1k"),
            (34035, "~34k"), (52399, "~52.4k"), (99999, "~100k"),
            (100000, "~100k"), (100500, "~101k"), (396288, "~396k"),
            (150854, "~151k"),
        ]:
            with self.subTest(count=count):
                self.assertEqual(sync.format_stars(count), expected)

    def test_insert_replace_and_repeat(self):
        expected = LINE.replace(" - ", " ⭐ ~52.4k - ")
        for line in (LINE, expected, expected.replace("52.4k", "900")):
            self.assertEqual(sync.update_line(line, DATA), expected)

    def test_archived(self):
        for chinese, marker in [(False, " (archived)"), (True, "（已归档）")]:
            data = dict(DATA, archived=True)
            result = sync.update_line(LINE, data, chinese)
            self.assertTrue(result.endswith("Description" + marker))
            self.assertEqual(sync.update_line(result, data, chinese), result)

    @patch("sync_repos.urlopen")
    def test_token_only_for_github(self, open_url):
        open_url.return_value.__enter__.return_value = io.BytesIO(
            b'{"stargazers_count": 52399, "archived": false}'
        )
        with patch.dict(os.environ, GITHUB_TOKEN="test"):
            self.assertEqual(sync.fetch(URL), DATA)
            request = open_url.call_args.args[0]
            self.assertEqual(request.full_url, "https://api.github.com/repos/Org/Repo")
            self.assertEqual(request.get_header("Authorization"), "Bearer test")
            sync.fetch("https://example.org")
            self.assertIsNone(open_url.call_args.args[0].get_header("Authorization"))

    @patch("sync_repos.urlopen")
    def test_fetch_retries_transient_but_not_404(self, open_url):
        resp = io.BytesIO(b'{"stargazers_count": 52399, "archived": false}')
        open_url.side_effect = [OSError("ssl eof"), resp]
        self.assertEqual(sync.fetch(URL), DATA)
        self.assertEqual(open_url.call_count, 2)

        open_url.reset_mock()
        open_url.side_effect = HTTPError(URL, 404, "Not Found", {}, None)
        with self.assertRaises(HTTPError):
            sync.fetch(URL)
        self.assertEqual(open_url.call_count, 1)


class CommandTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        self.en, self.zh = [root / name for name in sync.FILES]
        self.en.write_text("> 📅 **Last Updated**: 2026-01-01 · note\n" + LINE + "\n")
        self.zh.write_text("> 📅 **最后更新时间**: 2026-01-01 · 说明\n" + LINE.lower() + "\n")
        root_patch = patch.object(sync, "ROOT", root)
        root_patch.start()
        self.addCleanup(root_patch.stop)
        fetch_patch = patch.object(sync, "fetch", return_value=DATA)
        self.fetch = fetch_patch.start()
        self.addCleanup(fetch_patch.stop)

    def cli(self, *args):
        self.output = io.StringIO()
        with redirect_stderr(self.output), redirect_stdout(self.output):
            return sync.main(args)

    def test_dry_run_and_deduplication(self):
        before = self.en.read_bytes(), self.zh.read_bytes()
        self.assertEqual(self.cli("--update", "--dry-run"), 0)
        self.fetch.assert_called_once_with(URL.lower())
        self.assertEqual(before, (self.en.read_bytes(), self.zh.read_bytes()))

    def test_dates_follow_changes_in_either_file(self):
        self.en.write_text(self.en.read_text().replace(LINE, sync.update_line(LINE, DATA)))
        self.assertEqual(self.cli("--update", "--date", "2026-12-16"), 0)
        self.assertEqual(self.cli("--update", "--date", "2026-12-17"), 0)
        for path in (self.en, self.zh):
            self.assertIn("2026-12-16 · ", path.read_text())
            self.assertIn("⭐ ~52.4k", path.read_text())

    def test_duplicate_url(self):
        self.en.write_text(self.en.read_text() + LINE.lower() + "\n")
        self.assertEqual(self.cli("--validate-pr"), 1)
        self.assertIn("README.md:3: duplicate URL", self.output.getvalue())

    def test_malformed_entries(self):
        for invalid in [LINE.split(" - ")[0], LINE.replace(" - ", " ⭐ many - "),
                        LINE[2:], "- broken", LINE.replace("Description", " ")]:
            with self.subTest(line=invalid):
                self.en.write_text(invalid)
                self.assertEqual(self.cli("--validate-pr"), 1)
                self.assertIn("invalid entry", self.output.getvalue())

    def test_case_insensitive_parity_and_missing(self):
        self.assertEqual(self.cli("--validate-pr"), 0)
        self.fetch.assert_not_called()
        self.zh.write_text(LINE.replace("Org", "Other"))
        self.assertEqual(self.cli("--validate-pr"), 1)
        self.assertIn("README.zh-CN.md: missing " + URL.lower(), self.output.getvalue())
        self.assertIn("README.md: missing https://github.com/other/repo", self.output.getvalue())

    def test_ignores_horizontal_rules_and_code_fences(self):
        extra = "\n---\n\n```text\n- not an entry\n```\n\n---\n"
        self.en.write_text(self.en.read_text() + extra)
        self.zh.write_text(self.zh.read_text() + extra)
        self.assertEqual(self.cli("--validate-pr"), 0)

    def test_check_links(self):
        external = "https://example.org/List"
        for path in (self.en, self.zh):
            path.write_text(path.read_text() + LINE.replace(URL, external))
        self.fetch.side_effect = [TimeoutError("timeout"), DATA]
        self.assertEqual(self.cli("--validate-pr", "--check-links"), 1)
        self.assertEqual([c.args[0] for c in self.fetch.call_args_list], [external, URL.lower()])
        self.assertIn(external, self.output.getvalue())

    def test_non_github_parity(self):
        external = "https://huggingface.co/Qwen/Qwen4-35B-A3B"
        self.en.write_text(self.en.read_text() + LINE.replace(URL, external))
        self.assertEqual(self.cli("--validate-pr"), 1)
        self.assertIn("README.zh-CN.md: missing " + external, self.output.getvalue())

    def test_mixed_results(self):
        for path in (self.en, self.zh):
            path.write_text(path.read_text() + LINE.replace("Repo", "Missing"))
        self.fetch.side_effect = [TimeoutError(), DATA, TimeoutError(), DATA]
        self.assertEqual(self.cli("--update", "--strict"), 1)
        self.assertNotIn("⭐", self.en.read_text())
        self.assertEqual(self.cli("--update"), 0)
        for path in (self.en, self.zh):
            self.assertEqual(path.read_text().count("⭐"), 1)

    def test_404_exit_codes(self):
        self.fetch.side_effect = HTTPError(URL, 404, "Not Found", {}, None)
        self.assertEqual(self.cli("--update"), 0)
        self.assertIn("404", self.output.getvalue())
        self.assertEqual(self.cli("--update", "--strict"), 1)
        self.assertEqual(self.cli("--validate-pr", "--check-links"), 1)
        self.assertIn(URL.lower(), self.output.getvalue())

    def test_invalid_arguments(self):
        for args in [[], ["--update", "--validate-pr"], ["--update", "--check-links"],
                     ["--validate-pr", "--dry-run"], ["--update", "--date", "2026-02-30"]]:
            with self.subTest(args=args), self.assertRaises(SystemExit) as error:
                self.cli(*args)
            self.assertEqual(error.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
