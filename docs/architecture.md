# Architecture

## Project Purpose

`energy_modeler_units` is an open-source Python package for unit conversions commonly needed in energy modeling workflows. The package is intended to provide clear, reliable, and well-tested conversions for engineers, analysts, researchers, and software developers who work with building energy models, performance data, equipment specifications, and related calculations.

The initial goal is to create a small, focused foundation that can grow carefully over time. Version 0.1 should prioritize correctness, readable APIs, transparent assumptions, and documentation over broad unit coverage.

## Target Users

The project is designed for:

- Building energy modelers who need repeatable conversions between common engineering units.
- Energy analysts working with simulation outputs, benchmarking data, and reporting workflows.
- Sustainability and building performance consultants preparing calculations for clients or project teams.
- Researchers and students who need transparent unit conversion utilities in notebooks or scripts.
- Python developers building tools around energy modeling, HVAC analysis, or building performance data.

## v0.1 Supported Domains

Version 0.1 will focus on three practical domains.

### Energy Conversion

Energy conversion covers direct conversions between common energy units used in modeling, reporting, and utility data analysis.

Potential examples include conversions among units such as:

- joules
- kilojoules
- watt-hours
- kilowatt-hours
- megawatt-hours
- British thermal units
- therms

### Energy Intensity Conversion

Energy intensity conversion covers normalized energy metrics, especially values expressed per unit area. These conversions are common in benchmarking, energy use intensity reporting, and cross-region comparison.

Potential examples include conversions among units such as:

- kWh/m2
- kWh/ft2
- Btu/ft2
- kBtu/ft2
- MJ/m2

The package should make area normalization explicit so users can understand whether a conversion changes only the energy unit, only the area unit, or both.

### Thermal Conversion

Thermal conversion covers common building-envelope performance units. These conversions are important when moving between metric and imperial construction specifications or comparing energy model inputs.

Version 0.1 should treat this as a broader `thermal` domain rather than a narrow insulation module:

- R-value and RSI conversions belong to thermal resistance.
- U-factor and U-value conversions belong to thermal transmittance.
- The thermal domain may later expand to include conductivity and other thermal properties.

Potential examples include conversions among values such as:

- R-value in imperial units
- RSI value in metric units
- U-factor in imperial units
- U-value in metric units

The package should document assumptions clearly because thermal resistance and thermal transmittance are reciprocals, and mistakes can produce materially different modeling inputs.

## v0.1 Non-goals

Version 0.1 will not attempt to support every energy-related calculation. The first release should stay focused and maintainable by excluding adjacent domains that require additional data sources, policy assumptions, or modeling context.

Version 0.1 will not support:

- Currency conversion.
- Carbon emission factor calculations.
- Fuel-specific energy content databases.
- Weather normalization.
- Whole-building energy modeling calculations.

These may be valuable future capabilities, but they should not be part of the initial package scope. Keeping them out of v0.1 helps the project establish a correct, testable unit-conversion core before expanding into higher-level analytical workflows.

## Proposed Package Structure

The package should use a `src` layout so imports in development behave more like installed package imports. A proposed future structure is:

```text
energy-modeler-unit-converter/
├── docs/
│   └── architecture.md
├── examples/
│   └── ...
├── src/
│   └── energy_modeler_units/
│       ├── __init__.py
│       │
│       ├── energy/
│       │   ├── __init__.py
│       │   ├── units.py
│       │   └── conversion.py
│       │
│       ├── intensity/
│       │   ├── __init__.py
│       │   └── conversion.py
│       │
│       ├── thermal/
│       │   ├── __init__.py
│       │   ├── r_value.py
│       │   └── u_value.py
│       │
│       ├── constants.py
│       └── exceptions.py
├── tests/
│   ├── test_energy.py
│   ├── test_intensity.py
│   └── test_thermal.py
├── pyproject.toml
├── README.md
└── LICENSE
```

Proposed responsibilities:

- `energy_modeler_units/__init__.py`: defines the package boundary and exposes the intentionally small public API for the project.
- `energy/`: contains direct energy unit conversion functionality.
- `energy/__init__.py`: exposes public energy-domain helpers when they are implemented.
- `energy/units.py`: stores energy unit definitions, aliases, and conversion metadata.
- `energy/conversion.py`: contains algorithms for converting between supported energy units.
- `intensity/`: contains energy intensity conversion functionality for energy-per-area values.
- `intensity/__init__.py`: exposes public intensity-domain helpers when they are implemented.
- `intensity/conversion.py`: contains algorithms for converting normalized energy values, including conversions that involve both energy units and area units.
- `thermal/`: contains building-envelope thermal property conversions.
- `thermal/__init__.py`: exposes public thermal-domain helpers when they are implemented.
- `thermal/r_value.py`: contains thermal resistance conversions, including R-value and RSI conversions.
- `thermal/u_value.py`: contains thermal transmittance conversions, including U-factor and U-value conversions.
- `constants.py`: stores shared constants used across domains, such as physical conversion factors or standard area conversions.
- `exceptions.py`: defines package-specific exceptions for unsupported units, invalid values, and other user-facing errors.
- `tests/`: contains focused tests for conversion accuracy, invalid inputs, unsupported units, and public API behavior.
- `examples/`: contains short usage examples for common workflows.
- `docs/`: contains design notes and user-facing technical documentation.

This structure is proposed only; no Python implementation is introduced by this document.

## Design Principles

### Correctness First

Unit conversion libraries must be boring in the best possible way: predictable, accurate, and unsurprising. Conversion factors should be traceable, tests should cover representative values, and edge cases should be handled intentionally.

### Explicit Units

APIs should make source and target units clear. Avoid behavior that depends on hidden defaults or ambiguous unit strings. When abbreviations could be confused, documentation should explain the accepted meaning.

### Small Public API

Version 0.1 should expose a minimal, stable public API. Internal organization can evolve, but user-facing function names and supported units should change cautiously once released.

### Separation of Conversion Data and Logic

Conversion factors and unit definitions should be stored separately from conversion algorithms. Unit data should be easy to review, update, and extend as the package supports more units over time. Conversion logic should remain simple, predictable, and testable so calculations are easy to reason about and defects are easier to isolate.

### Clear Error Handling

Unsupported units should produce clear, user-facing errors that explain what went wrong and, where practical, which units are supported. Invalid inputs should be handled intentionally rather than accidentally leaking confusing behavior. The package should avoid exposing low-level Python exceptions where package-specific errors would be clearer for users.

### No Hidden Domain Assumptions

Energy modeling often mixes metric and imperial units, gross and net floor areas, site and source energy, and different reporting conventions. The package should avoid guessing domain context. If a conversion requires an assumption, that assumption should be visible in the function name, parameters, or documentation.

### Type-Friendly and Testable

The package should be friendly to static analysis and simple to test. Functions should prefer plain Python types, deterministic behavior, and focused validation errors.

### Documentation Alongside Code

Every supported conversion domain should have accompanying documentation that explains supported units, formulas, assumptions, and examples. Documentation should grow with the implementation instead of being treated as a final polish step.
