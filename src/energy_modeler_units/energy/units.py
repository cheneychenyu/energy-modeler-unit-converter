"""Energy unit definitions for conversion through Joules.

Each value in ``ENERGY_UNITS_TO_JOULES`` represents the number of Joules in
one unit. Conversion algorithms should use this table instead of hardcoding
pairwise conversions.
"""

ENERGY_UNITS_TO_JOULES: dict[str, float] = {
    "J": 1.0,
    "kJ": 1_000.0,
    "MJ": 1_000_000.0,
    "GJ": 1_000_000_000.0,
    "Wh": 3_600.0,
    "kWh": 3_600_000.0,
    "MWh": 3_600_000_000.0,
    "Btu": 1_055.05585262,
    "kBtu": 1_055_055.85262,
    "MMBtu": 1_055_055_852.62,
    "Therm": 105_505_585.262,
}

SUPPORTED_ENERGY_UNITS: tuple[str, ...] = tuple(ENERGY_UNITS_TO_JOULES)
