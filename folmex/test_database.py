import unittest

from django.core.exceptions import ImproperlyConfigured

from folmex.database import parse_database_url


class DatabaseURLTests(unittest.TestCase):
    url = "mysql://test_user:test_password@database.example:32108/folmexbot"

    def test_plain_url_and_pasted_environment_lines(self):
        variants = [
            self.url,
            "  " + self.url + "\n",
            "DATABASE_URL=" + self.url,
            "MYSQL_URL=" + self.url,
            'DATABASE_URL="' + self.url + '"',
            "export DATABASE_URL = '" + self.url + "'",
            '"DATABASE_URL=' + self.url + '"',
        ]
        for value in variants:
            with self.subTest(value=value):
                config = parse_database_url(value)
                self.assertEqual(config["ENGINE"], "django.db.backends.mysql")
                self.assertEqual(config["HOST"], "database.example")
                self.assertEqual(config["PORT"], 32108)
                self.assertEqual(config["NAME"], "folmexbot")
                self.assertEqual(config["PASSWORD"], "test_password")
                self.assertEqual(config["CONN_MAX_AGE"], 60)

    def test_percent_encoded_credentials_and_query_options(self):
        config = parse_database_url("mysql://user:p%40ss%3Aword@database.example:3306/folmexbot?connect_timeout=10")
        self.assertEqual(config["PASSWORD"], "p@ss:word")
        self.assertEqual(config["OPTIONS"]["connect_timeout"], 10)

    def test_invalid_value_has_actionable_error_without_credentials(self):
        for value in ["", "DATABASE_URL=", "database.example/folmexbot", "mysql://user:private-password@/folmexbot", "mysql://user:private-password@host:invalid/folmexbot"]:
            with self.subTest(value=value), self.assertRaises(ImproperlyConfigured) as error:
                parse_database_url(value)
            self.assertIn("DATABASE_URL", str(error.exception))
            self.assertNotIn("private-password", str(error.exception))

    def test_other_supported_database_urls_remain_supported(self):
        config = parse_database_url("postgresql://user:pass@database.example:5432/folmexbot")
        self.assertEqual(config["ENGINE"], "django.db.backends.postgresql")


if __name__ == "__main__":
    unittest.main()
