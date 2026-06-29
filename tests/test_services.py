import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from social_impact_crew.services import (
    format_pollution_report,
    format_weather_report,
    get_weather_condition,
)


class ServiceFormattingTests(unittest.TestCase):
    def test_weather_condition_known_code(self):
        self.assertEqual(get_weather_condition(0), "Clear Sky")

    def test_weather_condition_unknown_code(self):
        self.assertEqual(get_weather_condition(999), "Unknown Weather")

    def test_format_weather_report_contains_core_values(self):
        report = format_weather_report(
            {
                "temperature": 31,
                "feels_like": 34,
                "humidity": 70,
                "wind_speed": 12,
                "weather_code": 2,
            }
        )

        self.assertIn("WEATHER REPORT", report)
        self.assertIn("31 C", report)
        self.assertIn("Partly Cloudy", report)

    def test_format_pollution_report_contains_core_values(self):
        report = format_pollution_report(
            {
                "aqi": 75,
                "pm25": 20,
                "pm10": 42,
                "no2": 12,
                "o3": 31,
            }
        )

        self.assertIn("POLLUTION REPORT", report)
        self.assertIn("AQI    : 75", report)
        self.assertIn("PM2.5  : 20 ug/m3", report)


if __name__ == "__main__":
    unittest.main()
