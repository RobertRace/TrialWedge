# TrialWedge

A Python program for performing Trial Wedge Analysis on retaining walls, using [handcalcs](https://github.com/connorferster/handcalcs) to display engineering-style formatted calculations.

## Overview

The **Trial Wedge Method** is a graphical/analytical technique used in geotechnical engineering to determine the active earth pressure on retaining walls. This method involves:

1. Assuming various potential failure planes (wedges) behind the wall
2. Calculating the weight of each wedge
3. Using force equilibrium to find the lateral thrust
4. Identifying the critical wedge that produces the maximum thrust

This project provides Python tools to perform trial wedge analysis with calculations rendered using handcalcs for clear engineering documentation.

## Features

- Complete trial wedge analysis for retaining walls
- Support for inclined walls and sloped backfill
- Wall friction consideration
- Surcharge loading effects
- Comparison with Coulomb's method
- **handcalcs** integration for formatted calculation output
- Visualization of thrust curves and wedge geometry

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/RobertRace/TrialWedge.git
   cd TrialWedge
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Command Line Example

Run the example script:
```bash
python example.py
```

This will:
- Perform a trial wedge analysis with sample parameters
- Compare results with Coulomb's method
- Generate a visualization plot (`trial_wedge_analysis.png`)

### Jupyter Notebook

For the best experience with handcalcs rendered equations, open the Jupyter notebook:

```bash
jupyter notebook trial_wedge_analysis.ipynb
```

### Python API

```python
from trial_wedge import TrialWedgeAnalysis
from trial_wedge.analysis import SoilProperties, WallGeometry

# Define soil properties
soil = SoilProperties(
    gamma=18.0,  # Unit weight (kN/m³)
    phi=30.0,    # Friction angle (degrees)
    c=0.0        # Cohesion (kPa)
)

# Define wall geometry
wall = WallGeometry(
    H=5.0,       # Wall height (m)
    beta=0.0,    # Wall inclination (degrees)
    alpha=0.0,   # Backfill slope (degrees)
    delta=20.0   # Wall friction angle (degrees)
)

# Create analysis object with optional surcharge
analysis = TrialWedgeAnalysis(soil, wall, surcharge=10.0)

# Find the critical wedge
result = analysis.find_critical_wedge()

print(f"Critical failure angle: {result.theta:.2f}°")
print(f"Weight of critical wedge: {result.weight:.2f} kN/m")
print(f"Maximum lateral thrust: {result.thrust:.2f} kN/m")
```

## Theory

### Trial Wedge Method

The trial wedge method determines the active earth pressure by:

1. **Wedge Weight Calculation**: For a failure plane at angle θ from horizontal:
   - Base width: B = H / tan(θ)
   - Area: A = 0.5 × H × B
   - Weight: W = γ × A + q × B (including surcharge)

2. **Force Equilibrium**: The lateral thrust P is calculated using:
   ```
   P = W × sin(θ - φ) / cos(θ - φ - δ - β)
   ```
   where:
   - θ = failure plane angle
   - φ = soil friction angle
   - δ = wall friction angle
   - β = wall inclination

3. **Critical Wedge**: The failure plane that produces the maximum thrust is the critical wedge, representing the active earth pressure condition.

### Coulomb's Method Comparison

For verification, results are compared with Coulomb's active earth pressure coefficient:

```
Ka = cos²(φ - β) / [cos²(β) × cos(β + δ) × (1 + √(sin(φ + δ)sin(φ - α) / cos(β + δ)cos(β - α)))²]
```

## Project Structure

```
TrialWedge/
├── trial_wedge/
│   ├── __init__.py          # Package initialization
│   └── analysis.py           # Main analysis module
├── example.py                 # Command-line example script
├── trial_wedge_analysis.ipynb # Jupyter notebook with handcalcs
├── requirements.txt           # Python dependencies
├── LICENSE                    # Apache 2.0 License
└── README.md                  # This file
```

## Dependencies

- **numpy** >= 1.26.0 - Numerical computations
- **matplotlib** >= 3.8.0 - Visualization
- **handcalcs** >= 1.8.0 - Engineering calculation rendering

## License

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

## References

- Bowles, J.E. (1996). Foundation Analysis and Design, 5th Edition
- Das, B.M. (2015). Principles of Foundation Engineering, 8th Edition
- [handcalcs documentation](https://github.com/connorferster/handcalcs)
