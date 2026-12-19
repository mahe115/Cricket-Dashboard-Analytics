import ast
import importlib
import os
from pathlib import Path
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from utils.api_config import RAPIDAPI_HOST, get_api_headers, get_api_key


class APIConfigTests(unittest.TestCase):
    def test_environment_has_priority(self):
        with patch.dict(os.environ, {"RAPIDAPI_KEY": " dummy-test-key "}, clear=True):
            with patch.dict(sys.modules, {"streamlit": SimpleNamespace(secrets={"RAPIDAPI_KEY": "fallback"})}):
                self.assertEqual(get_api_headers(), {
                    "X-RapidAPI-Key": "dummy-test-key",
                    "X-RapidAPI-Host": RAPIDAPI_HOST,
                })

    def test_streamlit_fallback(self):
        with patch.dict(os.environ, {}, clear=True):
            with patch.dict(sys.modules, {"streamlit": SimpleNamespace(secrets={"RAPIDAPI_KEY": "dummy-streamlit-key"})}):
                self.assertEqual(get_api_key(), "dummy-streamlit-key")

    def test_missing_or_blank_key(self):
        with patch.dict(os.environ, {"RAPIDAPI_KEY": "  "}, clear=True):
            with patch.dict(sys.modules, {"streamlit": SimpleNamespace(secrets={})}):
                self.assertIsNone(get_api_headers())

    def test_missing_secrets_file(self):
        class MissingSecrets:
            def get(self, *args):
                raise FileNotFoundError("no local secrets file")

        with patch.dict(os.environ, {}, clear=True):
            with patch.dict(sys.modules, {"streamlit": SimpleNamespace(secrets=MissingSecrets())}):
                self.assertIsNone(get_api_key())


    def test_api_helpers_do_not_call_network_without_key(self):
        fake_requests = Mock()
        with patch.dict(sys.modules, {"requests": fake_requests}):
            api_utils = importlib.import_module("utils.api_utils")
            with patch.object(api_utils, "get_api_headers", return_value=None):
                self.assertFalse(api_utils.check_api_connection())
                self.assertIsNone(api_utils.make_api_request("matches/v1/live"))
            fake_requests.get.assert_not_called()

    def test_query_count_matches_documentation(self):
        source = Path(__file__).resolve().parents[1] / "pages" / "sql_queries.py"
        tree = ast.parse(source.read_text(encoding="utf-8"))
        func = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "get_all_queries")
        queries = next(n.value for n in func.body if isinstance(n, ast.Return))
        counts = {}
        for item in queries.elts:
            difficulty = next(v.value for k, v in zip(item.keys, item.values) if k.value == "difficulty")
            counts[difficulty] = counts.get(difficulty, 0) + 1
        self.assertEqual(counts, {"Beginner": 8, "Intermediate": 8, "Advanced": 7})


if __name__ == "__main__":
    unittest.main()
