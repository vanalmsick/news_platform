"""Tests for markets app"""

from django.test import SimpleTestCase

from markets.scrape import combine_sector_country


class CombineSectorCountryTest(SimpleTestCase):
    """The tagline shown under a stock's name"""

    def test_both(self):
        self.assertEqual(combine_sector_country("Technology", "United States"), "Technology, United States")

    def test_no_sector(self):
        self.assertEqual(combine_sector_country("", "United States"), "United States")

    def test_no_country(self):
        self.assertEqual(combine_sector_country("Technology", ""), "Technology")

    def test_neither(self):
        self.assertIsNone(combine_sector_country("", ""))
