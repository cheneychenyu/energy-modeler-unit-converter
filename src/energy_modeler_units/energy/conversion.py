"""Energy unit conversion functions."""

from energy_modeler_units.energy.units import ENERGY_UNITS_TO_JOULES, SUPPORTED_ENERGY_UNITS


class UnsupportedEnergyUnitError(ValueError):
    """Raised when an energy conversion receives an unsupported unit."""


def convert_energy(value: float, from_unit: str, to_unit: str) -> float:
    """Convert an energy value from one supported unit to another.

    Conversion is performed by first converting the source value to Joules,
    then converting from Joules to the target unit. This keeps the conversion
    engine simple and avoids hardcoded pairwise conversion paths.

    Args:
        value: Numeric energy value to convert.
        from_unit: Unit of ``value``. Must be one of ``SUPPORTED_ENERGY_UNITS``.
        to_unit: Desired output unit. Must be one of ``SUPPORTED_ENERGY_UNITS``.

    Returns:
        The converted energy value.

    Raises:
        UnsupportedEnergyUnitError: If ``from_unit`` or ``to_unit`` is not supported.
    """
    from_factor = _joule_factor_for(from_unit)
    to_factor = _joule_factor_for(to_unit)

    value_in_joules = value * from_factor
    return value_in_joules / to_factor


def _joule_factor_for(unit: str) -> float:
    """Return the Joule conversion factor for a supported energy unit."""
    try:
        return ENERGY_UNITS_TO_JOULES[unit]
    except KeyError as exc:
        supported_units = ", ".join(SUPPORTED_ENERGY_UNITS)
        raise UnsupportedEnergyUnitError(
            f"Unsupported energy unit '{unit}'. Supported units are: {supported_units}."
        ) from None

