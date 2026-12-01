import os
import sys
import unittest
from decimal import Decimal

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "skills", "india-mode", "scripts"))
import inr  # noqa: E402


class FormatTests(unittest.TestCase):
    def test_grouping(self):
        self.assertEqual(inr.format_inr(1234567), "₹12,34,567")
        self.assertEqual(inr.format_inr(1234567.5), "₹12,34,567.50")
        self.assertEqual(inr.format_inr(999), "₹999")
        self.assertEqual(inr.format_inr(1000), "₹1,000")
        self.assertEqual(inr.format_inr(100000), "₹1,00,000")
        self.assertEqual(inr.format_inr(123456789012), "₹1,23,45,67,89,012")
        self.assertEqual(inr.format_inr(-50000), "-₹50,000")
        self.assertEqual(inr.format_inr("₹1,00,000"), "₹1,00,000")
        self.assertEqual(inr.format_inr(499, decimals=2), "₹499.00")

    def test_short(self):
        self.assertEqual(inr.short_inr(125000000), "₹12.5 crore")
        self.assertEqual(inr.short_inr(450000), "₹4.5 lakh")
        self.assertEqual(inr.short_inr(10000000), "₹1 crore")
        self.assertEqual(inr.short_inr(45000), "₹45,000")
        self.assertEqual(inr.short_inr(12345000000000), "₹12,34,500 crore")


class WordsTests(unittest.TestCase):
    def test_words(self):
        self.assertEqual(inr.amount_in_words(1234567),
                         "Twelve lakh thirty-four thousand five hundred sixty-seven rupees only")
        self.assertEqual(inr.amount_in_words(59000), "Fifty-nine thousand rupees only")
        self.assertEqual(inr.amount_in_words(1), "One rupee only")
        self.assertEqual(inr.amount_in_words(0), "Zero rupees only")
        self.assertEqual(inr.amount_in_words(100.5), "One hundred rupees and fifty paise only")
        self.assertEqual(inr.amount_in_words(10000000), "One crore rupees only")
        self.assertEqual(inr.amount_in_words(1000000000000), "One lakh crore rupees only")


class GstTests(unittest.TestCase):
    def test_exclusive_intrastate(self):
        r = inr.gst_breakup(50000, 18)
        self.assertEqual(r["total_tax"], "9000.00")
        self.assertEqual(r["cgst"], "4500.00")
        self.assertEqual(r["sgst"], "4500.00")
        self.assertEqual(r["total"], "59000.00")

    def test_exclusive_interstate(self):
        r = inr.gst_breakup(50000, 18, interstate=True)
        self.assertEqual(r["igst"], "9000.00")
        self.assertNotIn("cgst", r)

    def test_inclusive(self):
        r = inr.gst_breakup(999, 18, inclusive=True)
        self.assertEqual(r["taxable_value"], "846.61")
        self.assertEqual(r["total"], "999.00")
        self.assertEqual(Decimal(r["cgst"]) + Decimal(r["sgst"]), Decimal(r["total_tax"]))
        self.assertEqual(Decimal(r["taxable_value"]) + Decimal(r["total_tax"]), Decimal("999.00"))

    def test_odd_split_sums(self):
        r = inr.gst_breakup("0.05", 18)  # tax 0.01 -> cannot split evenly
        self.assertEqual(Decimal(r["cgst"]) + Decimal(r["sgst"]), Decimal(r["total_tax"]))


class GstinTests(unittest.TestCase):
    def test_valid_known(self):
        r = inr.validate_gstin("27AAPFU0939F1ZV")
        self.assertTrue(r["valid"], r)
        self.assertEqual(r["state"], "Maharashtra")
        self.assertEqual(r["pan"], "AAPFU0939F")

    def test_generated_checksum_roundtrip(self):
        base = "36ABCDE1234F1Z"
        full = base + inr.gstin_checksum_char(base)
        self.assertTrue(inr.validate_gstin(full)["valid"])
        self.assertEqual(inr.validate_gstin(full)["state"], "Telangana")

    def test_bad_checksum(self):
        r = inr.validate_gstin("27AAPFU0939F1ZA")
        self.assertFalse(r["valid"])
        self.assertIn("Checksum", r["errors"][0])

    def test_bad_pattern(self):
        self.assertFalse(inr.validate_gstin("12345")["valid"])
        self.assertFalse(inr.validate_gstin("27AAPFU0939F1XV")["valid"])


class PppTests(unittest.TestCase):
    def test_suggest(self):
        r = inr.ppp_suggest(29, 88, 0.35)
        self.assertEqual(r["straight_conversion"], "₹2,552")
        self.assertEqual(r["ppp_adjusted_raw"], "₹893")
        self.assertEqual(r["suggestions"]["value"], "₹799")
        self.assertEqual(r["suggestions"]["balanced"], "₹899")
        self.assertEqual(r["suggestions"]["premium"], "₹999")

    def test_requires_positive_fx(self):
        with self.assertRaises(ValueError):
            inr.ppp_suggest(29, 0)


class PinTests(unittest.TestCase):
    def test_pins(self):
        self.assertEqual(inr.pin_lookup("500032")["likely_state"], "Telangana")
        self.assertEqual(inr.pin_lookup("560001")["likely_state"], "Karnataka")
        self.assertEqual(inr.pin_lookup("403001")["likely_state"], "Goa")
        self.assertEqual(inr.pin_lookup("110001")["likely_state"], "Delhi")
        self.assertFalse(inr.pin_lookup("012345")["valid"])
        self.assertFalse(inr.pin_lookup("5000")["valid"])


class CliTests(unittest.TestCase):
    def test_cli_exit_codes(self):
        self.assertEqual(inr.main(["format", "1234567"]), 0)
        self.assertEqual(inr.main(["gstin", "27AAPFU0939F1ZA"]), 1)
        self.assertEqual(inr.main(["--json", "gst", "999", "--rate", "18", "--inclusive"]), 0)
        self.assertEqual(inr.main(["words", "abc"]), 2)


if __name__ == "__main__":
    unittest.main()
