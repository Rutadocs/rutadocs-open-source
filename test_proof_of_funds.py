"""Tests for the proof-of-funds calculator."""

import unittest
from decimal import Decimal

from proof_of_funds import calculate_proof_of_funds, convert_currency


class CalculateProofOfFundsTests(unittest.TestCase):
    def test_full_breakdown_with_dependant_and_conversion(self):
        result = calculate_proof_of_funds(
            tuition=18000,
            monthly_living=1200,
            months=12,
            travel=1500,
            dependants=1,
            dependant_monthly_living=600,
            exchange_rate=0.92,
        )
        self.assertEqual(result.tuition, Decimal("18000.00"))
        self.assertEqual(result.living, Decimal("14400.00"))
        self.assertEqual(result.travel, Decimal("1500.00"))
        self.assertEqual(result.dependants_cost, Decimal("7200.00"))
        self.assertEqual(result.total, Decimal("41100.00"))
        self.assertEqual(result.converted_total, Decimal("37812.00"))

    def test_living_costs_scale_with_months(self):
        result = calculate_proof_of_funds(monthly_living=1000, months=6)
        self.assertEqual(result.living, Decimal("6000.00"))
        self.assertEqual(result.total, Decimal("6000.00"))

    def test_no_dependants_adds_nothing(self):
        result = calculate_proof_of_funds(
            tuition=5000, dependants=0, dependant_monthly_living=600, months=12
        )
        self.assertEqual(result.dependants_cost, Decimal("0.00"))
        self.assertEqual(result.total, Decimal("5000.00"))

    def test_multiple_dependants(self):
        result = calculate_proof_of_funds(
            months=10, dependants=2, dependant_monthly_living=500
        )
        self.assertEqual(result.dependants_cost, Decimal("10000.00"))

    def test_negative_amounts_are_rejected(self):
        with self.assertRaises(ValueError):
            calculate_proof_of_funds(tuition=-1)
        with self.assertRaises(ValueError):
            calculate_proof_of_funds(travel=-100)

    def test_months_must_be_positive(self):
        with self.assertRaises(ValueError):
            calculate_proof_of_funds(months=0)

    def test_exchange_rate_must_be_positive(self):
        with self.assertRaises(ValueError):
            calculate_proof_of_funds(tuition=1000, exchange_rate=0)


class ConvertCurrencyTests(unittest.TestCase):
    def test_conversion_rounds_to_cents(self):
        self.assertEqual(convert_currency("100.00", "0.333"), Decimal("33.30"))

    def test_conversion_rejects_negative_amount(self):
        with self.assertRaises(ValueError):
            convert_currency(-5, 1.2)


if __name__ == "__main__":
    unittest.main()
