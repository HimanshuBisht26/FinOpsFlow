import unittest
import pandas as pd

from src.finopsflow.validation import validate_billing_data

class TestBillingValidation(unittest.TestCase):

    def setUp(self):
        self.data = pd.DataFrame({
            "Provider": ["AWS"],
            "BillingAccountId": ["12345"],
            "BillingCurrency": ["USD"],
            "BillingPeriodStart": ["2026-01-01"],
            "BillingPeriodEnd": ["2026-01-31"],
            "ChargePeriodStart": ["2026-01-01"],
            "ChargePeriodEnd": ["2026-01-02"],
            "ServiceName": ["AmazonEC2"],
            "BilledCost": [10.50],
            "EffectiveCost": [12.00],
        })

    def test_valid_data(self):
        results = validate_billing_data(self.data, "AWS")
        self.assertTrue(all(
            value for key, value in results.items()
            if not key.startswith("normalized_duplicate_")
        ))

    def test_missing_required_column(self):
        data = self.data.drop(columns=["ServiceName"])
        results = validate_billing_data(data, "AWS")
        self.assertFalse(results["required_columns"])

    def test_missing_critical_value(self):
        data = self.data.copy()
        data["BillingAccountId"] = data["BillingAccountId"].astype(object)
        data.loc[0, "BillingAccountId"] = None
        results = validate_billing_data(data, "AWS")
        self.assertFalse(results["missing_critical_values"])

    def test_invalid_cost(self):
         data = self.data.copy()
         data["BilledCost"] = ["invalid"]
         results = validate_billing_data(data, "AWS")
         self.assertFalse(results["valid_cost_values"])

    def test_invalid_date_range(self):
        data = self.data.copy()
        data.loc[0, "ChargePeriodStart"] = "2026-02-05"
        data.loc[0, "ChargePeriodEnd"] = "2026-02-01"
        results = validate_billing_data(data, "AWS")
        self.assertFalse(results["valid_date_ranges"])

    def test_wrong_provider(self):
        results = validate_billing_data(self.data, "Azure")
        self.assertFalse(results["provider_consistency"])

    def test_duplicate_audit(self):
        data = pd.concat([self.data, self.data], ignore_index=True)
        results = validate_billing_data(data, "AWS")
        self.assertEqual(results["normalized_duplicate_rows"], 1)
        self.assertEqual(results["normalized_duplicate_groups"], 1)

if __name__ == "__main__":
    unittest.main()