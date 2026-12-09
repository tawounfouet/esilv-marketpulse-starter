import unittest
from unittest.mock import patch
from copy import deepcopy

from src.main import build_market_snapshot
from src.dashboard import create_app, create_base_100_figure


class TestDashboard(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.snapshot = build_market_snapshot()

    def test_snapshot_consistency(self):
        s = self.snapshot
        a = s["instrument_base_100"]
        b = s["benchmark_base_100"]

        self.assertEqual(
            [r["date"] for r in a],
            [r["date"] for r in b]
        )

        self.assertAlmostEqual(a[0]["value"], 100)
        self.assertAlmostEqual(b[0]["value"], 100)

        self.assertAlmostEqual(
            s["instrument_return"] - s["benchmark_return"],
            s["relative_performance"]
        )

    def test_figure(self):
        original = deepcopy(self.snapshot)

        for theme in ("dark", "light"):
            for show in (True, False):
                with self.subTest(theme=theme, benchmark=show):
                    fig = create_base_100_figure(
                        self.snapshot, theme, show
                    )

                    self.assertEqual(len(fig.data), 2 if show else 1)

                    keys = ["instrument", "benchmark"] if show else ["instrument"]

                    for trace, key in zip(fig.data, keys):
                        rows = self.snapshot[key + "_base_100"]

                        self.assertEqual(
                            list(trace.x),
                            [r["date"] for r in rows]
                        )

                        self.assertEqual(
                            list(trace.y),
                            [r["value"] for r in rows]
                        )

        self.assertEqual(self.snapshot, original)

    def test_app(self):
        with patch(
            "src.dashboard.build_market_snapshot",
            return_value=self.snapshot
        ) as build:
            app = create_app()

            client = app.server.test_client()
            self.assertEqual(client.get("/").status_code, 200)
            self.assertEqual(
                client.get("/_dash-layout").status_code, 200
            )

            build.assert_called_once()


if __name__ == "__main__":
    unittest.main()
