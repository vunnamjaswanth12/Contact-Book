import unittest
from unittest.mock import patch
import os
import json
import contact_book

class TestContactBook(unittest.TestCase):
    def setUp(self):
        # Backup existing contacts.json if it exists
        self.backup_exists = os.path.exists(contact_book.CONTACTS_FILE)
        if self.backup_exists:
            with open(contact_book.CONTACTS_FILE, 'r') as f:
                self.backup_content = f.read()
            os.remove(contact_book.CONTACTS_FILE)

    def tearDown(self):
        # Restore backup if it existed
        if os.path.exists(contact_book.CONTACTS_FILE):
            os.remove(contact_book.CONTACTS_FILE)
        if self.backup_exists:
            with open(contact_book.CONTACTS_FILE, 'w') as f:
                f.write(self.backup_content)

    def test_load_save_contacts(self):
        test_data = {"Alice": "1234567890", "Bob": "+1-234-567"}
        contact_book.save_contacts(test_data)
        loaded = contact_book.load_contacts()
        self.assertEqual(loaded, test_data)

    @patch('builtins.input', side_effect=["Charlie", "9876543210"])
    def test_add_contact_new(self, mock_input):
        contacts = {}
        contact_book.add_contact(contacts)
        self.assertIn("Charlie", contacts)
        self.assertEqual(contacts["Charlie"], "9876543210")

    @patch('builtins.input', side_effect=["Charlie", "n"]) # No overwrite
    def test_add_contact_existing_no_overwrite(self, mock_input):
        contacts = {"Charlie": "12345"}
        contact_book.add_contact(contacts)
        self.assertEqual(contacts["Charlie"], "12345")

    @patch('builtins.input', side_effect=["Charlie", "y", "9876543210"]) # Overwrite
    def test_add_contact_existing_overwrite(self, mock_input):
        contacts = {"Charlie": "12345"}
        contact_book.add_contact(contacts)
        self.assertEqual(contacts["Charlie"], "9876543210")

    @patch('builtins.input', side_effect=["charlie"])
    def test_search_contact_found(self, mock_input):
        contacts = {"Charlie": "12345", "Bob": "67890"}
        # Simply verifying search doesn't crash and works
        with patch('sys.stdout') as mock_stdout:
            contact_book.search_contact(contacts)
            # The search prints the matching contact
            # Let's ensure it doesn't raise error

    @patch('builtins.input', side_effect=["Charlie", "y"])
    def test_delete_contact_found(self, mock_input):
        contacts = {"Charlie": "12345", "Bob": "67890"}
        contact_book.delete_contact(contacts)
        self.assertNotIn("Charlie", contacts)
        self.assertIn("Bob", contacts)

if __name__ == '__main__':
    unittest.main()