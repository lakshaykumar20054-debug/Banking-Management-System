import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import main


class BankAccountTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = Path(self.temp_dir.name) / "account_data.json"
        self.data_file_patch = patch.object(main, "DATA_FILE", self.data_file)
        self.data_file_patch.start()
        self.account = main.BankAccount.create_demo_account()

    def tearDown(self):
        self.data_file_patch.stop()
        self.temp_dir.cleanup()

    def test_deposit_updates_and_saves_balance(self):
        self.account.deposit(500)
        self.assertEqual(self.account.check_balance(), 10500)
        saved = json.loads(self.data_file.read_text(encoding="utf-8"))
        self.assertEqual(saved["balance"], 10500)

    def test_withdrawal_updates_balance(self):
        self.account.withdraw(1250)
        self.assertEqual(self.account.check_balance(), 8750)

    def test_withdrawal_rejects_insufficient_balance(self):
        with self.assertRaisesRegex(ValueError, "Insufficient balance"):
            self.account.withdraw(15000)
        self.assertEqual(self.account.check_balance(), 10000)

    def test_non_positive_deposit_is_rejected(self):
        with self.assertRaises(ValueError):
            self.account.deposit(0)

    def test_pin_change_is_saved_and_verifiable(self):
        self.account.save()
        self.account.change_pin("1234", "5678")
        loaded, first_run = main.load_account()
        self.assertFalse(first_run)
        self.assertTrue(loaded.verify_pin("5678"))
        self.assertFalse(loaded.verify_pin("1234"))


if __name__ == "__main__":
    unittest.main()
