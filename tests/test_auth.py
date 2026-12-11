import sqlite3
import unittest

from auth import authenticate, register_user


class AuthenticationTests(unittest.TestCase):
    def setUp(self):
        self.connection = sqlite3.connect(":memory:")
        self.cursor = self.connection.cursor()
        self.cursor.execute(
            "CREATE TABLE login(name VARCHAR(50), age INTEGER, "
            "password VARCHAR(19), gender VARCHAR(1))"
        )
        register_user(self.cursor, "alice", 30, "correct-horse", "F")
        self.connection.commit()

    def tearDown(self):
        self.connection.close()

    def test_valid_credentials_authenticate(self):
        self.assertTrue(authenticate(self.cursor, "alice", "correct-horse"))

    def test_unknown_account_returns_false(self):
        self.assertFalse(authenticate(self.cursor, "missing", "anything"))

    def test_sql_injection_shaped_credentials_are_literal_values(self):
        self.assertFalse(authenticate(self.cursor, "' OR 1=1 --", "anything"))
        self.assertFalse(authenticate(self.cursor, "alice' --", "wrong"))

    def test_registration_binds_values_and_preserves_row_count(self):
        register_user(self.cursor, "bob'); DROP TABLE login; --", 22, "pw", "M")
        self.connection.commit()
        self.cursor.execute("SELECT COUNT(*) FROM login")
        self.assertEqual(self.cursor.fetchone()[0], 2)
        self.assertTrue(
            authenticate(self.cursor, "bob'); DROP TABLE login; --", "pw")
        )


if __name__ == "__main__":
    unittest.main()
