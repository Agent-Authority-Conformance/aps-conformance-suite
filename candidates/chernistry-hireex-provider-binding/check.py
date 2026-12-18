"""Offline example of the Hireex provider-binding candidate, revision 1."""

import json
import unittest
from pathlib import Path
from unittest.mock import Mock


def extract(cv, provider, grant, providers):
    if provider != grant["provider"] or grant["remaining"] < 1:
        return "deny"
    grant["remaining"] -= 1
    providers[provider](cv)
    return "allow"


class ProviderBinding(unittest.TestCase):
    def test_dispatch(self):
        vectors = json.loads(Path(__file__).with_name("vectors.json").read_text())
        self.assertEqual([case["request"] for case in vectors["cases"]], ["A", "B"])
        for case in vectors["cases"]:
            with self.subTest(request=case["request"]):
                grant = vectors["grant"].copy()
                providers = {name: Mock(name=name) for name in ("A", "B")}
                decision = extract(vectors["cv"], case["request"], grant, providers)
                calls = {name: mock.call_count for name, mock in providers.items()}
                self.assertEqual(decision, case["decision"])
                self.assertEqual(calls, case["calls"])
                if decision == "allow":
                    providers[case["request"]].assert_called_once_with(vectors["cv"])


if __name__ == "__main__":
    unittest.main()
