import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from phishing_analyzer import extract_urls, check_typosquatting

class TestPhishingAnalyzer(unittest.TestCase):
    def test_extract_urls(self):
        text = "Visit https://google.com and http://test.org"
        urls = extract_urls(text)
        self.assertEqual(len(urls), 2)
        self.assertIn("https://google.com", urls)
        
    def test_check_typosquatting(self):
        self.assertTrue(check_typosquatting("http://paypal-security-update.com"))
        self.assertFalse(check_typosquatting("https://google.com"))

if __name__ == '__main__':
    unittest.main()
