"""BMI calculations and basic input validation for Student BMI Tracker."""

import math


def validate_measurement(value, label):
    """Return a finite positive measurement as float, or raise ValueError."""
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{label} must be a number.") from exc
    if not math.isfinite(number) or number <= 0:
        raise ValueError(f"{label} must be a finite number greater than zero.")
    return number


def calculate_bmi(weight, height):
    """Calculate BMI from weight in kg and height in cm, rounded to 2 places."""
    weight = validate_measurement(weight, "Weight")
    height = validate_measurement(height, "Height")
    height_m = height / 100.0
    return round(weight / (height_m ** 2), 2)


def get_bmi_status(bmi):
    """Return the original tracker category for a BMI value."""
    bmi = float(bmi)
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25.0:
        return "Healthy weight"
    if bmi < 30.0:
        return "Overweight"
    return "Obese"
