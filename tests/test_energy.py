"""Tests for energy unit conversion."""

import pytest

from energy_modeler_units.energy import UnsupportedEnergyUnitError, convert_energy


def test_convert_kwh_to_mj() -> None:
    assert convert_energy(1.0, "kWh", "MJ") == pytest.approx(3.6)


def test_convert_mj_to_kwh() -> None:
    assert convert_energy(3.6, "MJ", "kWh") == pytest.approx(1.0)


def test_convert_energy_rejects_invalid_unit() -> None:
    with pytest.raises(UnsupportedEnergyUnitError, match="Unsupported energy unit 'calorie'"):
        convert_energy(1.0, "calorie", "J")
