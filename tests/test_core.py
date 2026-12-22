import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import unittest
from concrete_estimate_workbook import price_estimate


def rows(tax="0"):
    return [
        {"estimate_id": "E1", "category": "material", "description": "Ready mix", "quantity": "5.5", "unit": "yd3", "unit_price": "150", "tax_rate_pct": tax, "provenance": "REFERENCE", "source_note": "Example"},
        {"estimate_id": "E1", "category": "labor", "description": "Place and finish", "quantity": "400", "unit": "ft2", "unit_price": "4", "tax_rate_pct": "0", "provenance": "USER_SUPPLIED", "source_note": "Crew"},
    ]


class EstimateTests(unittest.TestCase):
    def test_documented_quote_example(self):
        _, s = price_estimate(rows(), 20, 30)
        self.assertEqual(s["subtotal"], 2425)
        self.assertEqual(s["markup"], 485)
        self.assertEqual(s["grand_total"], 2910)
        self.assertAlmostEqual(s["deposit_due"], 873)

    def test_line_level_tax(self):
        lines, s = price_estimate(rows("8.25"), 20, 30)
        self.assertAlmostEqual(lines[0]["tax"], 81.675)
        self.assertAlmostEqual(s["tax"], 81.675)
        self.assertAlmostEqual(s["grand_total"], 2991.675)

    def test_rejects_unknown_provenance(self):
        bad = rows(); bad[0]["provenance"] = "VERIFIED_MARKET"
        with self.assertRaises(ValueError):
            price_estimate(bad)


if __name__ == "__main__":
    unittest.main()
