"""Units that OpenHardwareMonitor reports sensor values in."""

UNITS = {
    "Temperature": "°C",
    "Load": "%",
    "Clock": "MHz",
    "Power": "W",
}


def unit_for(sensor_type: str) -> str:
    """Return the unit of a sensor type, such as °C for Temperature."""
    return UNITS.get(sensor_type, "")
