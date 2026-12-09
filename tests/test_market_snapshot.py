import unittest
from unittest.mock import patch

from src.main import build_market_snapshot


def make_rows(ticker, dates, prices):
    return [
        {"ticker": ticker, "date": date, "close": price}
        for date, price in zip(dates, prices)
    ]


class TestMarketSnapshot(unittest.TestCase):

    def check_snapshot(self, s):
        a = s["instrument_base_100"]
        b = s["benchmark_base_100"]

        self.assertGreaterEqual(len(a), 2)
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

    def test_bloomberg(self):
        s = build_market_snapshot("Bloomberg")
        self.assertIn("APPROVED_SAMPLE", s["provider"])
        self.check_snapshot(s)

    def test_yahoo(self):
        dates = ["2026-11-18", "2026-11-19"]
        a = make_rows("AAPL", dates, [100, 110])
        b = make_rows("SP500", dates, [200, 210])

        with patch("src.main.fetch_prices_for_ticker",
                   side_effect=[a, b]):
            s = build_market_snapshot("Yahoo")

        self.check_snapshot(s)
        self.assertAlmostEqual(s["instrument_return"], 10)
        self.assertAlmostEqual(s["benchmark_return"], 5)
        self.assertAlmostEqual(s["relative_performance"], 5)

    def test_unknown_provider(self):
        with self.assertRaises(ValueError):
            build_market_snapshot("Unknown")

    def test_common_dates(self):
        dates = [
            "2026-11-18",
            "2026-11-19",
            "2026-11-20"
        ]

        a = make_rows("AAPL", dates[:2], [100, 110])

        for n in (0, 1, 2):
            with self.subTest(common_dates=n):
                b_dates = dates[:n] + dates[2:]
                b = make_rows(
                    "SP500",
                    b_dates,
                    [200 + 10*i for i in range(len(b_dates))]
                )

                with patch("src.main.fetch_bloomberg_prices",
                           side_effect=[a, b]):
                    if n < 2:
                        with self.assertRaises(ValueError):
                            build_market_snapshot()
                    else:
                        s = build_market_snapshot()
                        self.check_snapshot(s)
                        self.assertEqual(
                            len(s["instrument_base_100"]), 2
                        )


if __name__ == "__main__":
    unittest.main()
