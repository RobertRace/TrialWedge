"""
Trial Wedge Analysis Module

This module implements the trial wedge method for calculating lateral earth
pressure on retaining walls. The trial wedge method is a graphical/analytical
method that considers various failure planes to find the critical wedge that
produces the maximum lateral thrust.

The analysis uses handcalcs to render calculations in engineering notation
when running in a Jupyter notebook environment.
"""

import math
from dataclasses import dataclass
from typing import Optional

import numpy as np

# Import handcalcs only when available (works best in Jupyter notebooks)
try:
    import handcalcs.render
    HANDCALCS_AVAILABLE = True
except (ImportError, NameError):
    HANDCALCS_AVAILABLE = False


@dataclass
class SoilProperties:
    """Properties of the soil backfill behind the retaining wall.

    Attributes:
        gamma: Unit weight of soil (kN/m³)
        phi: Angle of internal friction (degrees)
        c: Cohesion (kPa), default is 0 for cohesionless soil
    """

    gamma: float
    phi: float
    c: float = 0.0


@dataclass
class WallGeometry:
    """Geometry of the retaining wall.

    Attributes:
        H: Height of the wall (m)
        beta: Angle of wall from vertical (degrees), positive away from soil
        alpha: Angle of backfill slope (degrees), positive upward from horizontal
        delta: Wall friction angle (degrees)
    """

    H: float
    beta: float = 0.0
    alpha: float = 0.0
    delta: float = 0.0


@dataclass
class WedgeResult:
    """Result of a single trial wedge analysis.

    Attributes:
        theta: Angle of failure plane from horizontal (degrees)
        weight: Weight of the wedge (kN/m)
        thrust: Horizontal thrust from the wedge (kN/m)
    """

    theta: float
    weight: float
    thrust: float


class TrialWedgeAnalysis:
    """Trial Wedge Analysis for lateral earth pressure calculation.

    This class implements the trial wedge method to determine the active
    earth pressure on a retaining wall by analyzing multiple potential
    failure wedges and finding the critical one.

    Example:
        >>> soil = SoilProperties(gamma=18.0, phi=30.0)
        >>> wall = WallGeometry(H=5.0)
        >>> analysis = TrialWedgeAnalysis(soil, wall)
        >>> result = analysis.find_critical_wedge()
        >>> print(f"Critical thrust: {result.thrust:.2f} kN/m")
    """

    def __init__(
        self,
        soil: SoilProperties,
        wall: WallGeometry,
        surcharge: float = 0.0,
    ):
        """Initialize the trial wedge analysis.

        Args:
            soil: Soil properties
            wall: Wall geometry
            surcharge: Uniform surcharge on backfill (kPa)
        """
        self.soil = soil
        self.wall = wall
        self.surcharge = surcharge

    def calculate_wedge_weight(self, theta: float) -> float:
        """Calculate the weight of a trial wedge.

        Uses handcalcs for formatted calculation output.

        Args:
            theta: Angle of failure plane from horizontal (degrees)

        Returns:
            Weight of the wedge in kN/m
        """
        # Convert angles to radians
        theta_rad = math.radians(theta)
        beta_rad = math.radians(self.wall.beta)
        alpha_rad = math.radians(self.wall.alpha)

        H = self.wall.H
        gamma = self.soil.gamma

        # Calculate the length along the failure plane
        # For a simple case with vertical wall and horizontal backfill
        if abs(self.wall.beta) < 0.001 and abs(self.wall.alpha) < 0.001:
            # Simple geometry: right triangle
            L = H / math.sin(theta_rad)
            B = H / math.tan(theta_rad)
            area = 0.5 * H * B
        else:
            # More complex geometry with inclined wall/backfill
            tan_theta = math.tan(theta_rad)
            tan_beta = math.tan(beta_rad)
            tan_alpha = math.tan(alpha_rad)

            # Calculate wedge base width
            if abs(tan_theta - tan_alpha) > 0.001:
                B = H / (tan_theta - tan_alpha)
            else:
                B = 0.0

            # Calculate area accounting for wall inclination
            area = 0.5 * H * B * (1 + tan_beta * B / H)

        weight = gamma * area

        # Add surcharge contribution
        if self.surcharge > 0:
            weight += self.surcharge * B if B > 0 else 0.0

        return weight

    def calculate_thrust(self, theta: float) -> float:
        """Calculate the lateral thrust for a trial wedge.

        This uses the force polygon method where the weight of the wedge
        is resolved into components along the failure plane and
        perpendicular to the wall.

        Args:
            theta: Angle of failure plane from horizontal (degrees)

        Returns:
            Lateral thrust in kN/m
        """
        theta_rad = math.radians(theta)
        phi_rad = math.radians(self.soil.phi)
        delta_rad = math.radians(self.wall.delta)
        beta_rad = math.radians(self.wall.beta)

        W = self.calculate_wedge_weight(theta)

        # Calculate the reaction angle on the failure plane
        # R acts at angle phi to the normal of the failure plane

        # Force equilibrium gives:
        # P = W * sin(theta - phi) / cos(theta - phi - delta - beta)

        numerator_angle = theta_rad - phi_rad
        denominator_angle = theta_rad - phi_rad - delta_rad - beta_rad

        if abs(math.cos(denominator_angle)) < 0.001:
            return 0.0

        thrust = W * math.sin(numerator_angle) / math.cos(denominator_angle)

        # Thrust should be positive (acting against the wall)
        return max(thrust, 0.0)

    def analyze_wedge(self, theta: float) -> WedgeResult:
        """Analyze a single trial wedge.

        Args:
            theta: Angle of failure plane from horizontal (degrees)

        Returns:
            WedgeResult containing the analysis results
        """
        weight = self.calculate_wedge_weight(theta)
        thrust = self.calculate_thrust(theta)
        return WedgeResult(theta=theta, weight=weight, thrust=thrust)

    def find_critical_wedge(
        self,
        theta_min: Optional[float] = None,
        theta_max: Optional[float] = None,
        num_trials: int = 100,
    ) -> WedgeResult:
        """Find the critical failure wedge that produces maximum thrust.

        The method analyzes multiple trial wedges across a range of
        failure plane angles and identifies the one producing the
        maximum lateral thrust (active pressure).

        Args:
            theta_min: Minimum trial angle (degrees), default is phi
            theta_max: Maximum trial angle (degrees), default is 90
            num_trials: Number of trial wedges to analyze

        Returns:
            WedgeResult for the critical wedge
        """
        if theta_min is None:
            theta_min = self.soil.phi + 1.0
        if theta_max is None:
            theta_max = 89.0

        theta_values = np.linspace(theta_min, theta_max, num_trials)
        max_thrust = 0.0
        critical_result = WedgeResult(theta=theta_min, weight=0.0, thrust=0.0)

        for theta in theta_values:
            result = self.analyze_wedge(theta)
            if result.thrust > max_thrust:
                max_thrust = result.thrust
                critical_result = result

        return critical_result

    def get_thrust_curve(
        self,
        theta_min: Optional[float] = None,
        theta_max: Optional[float] = None,
        num_points: int = 50,
    ) -> tuple:
        """Get the thrust vs. angle curve for plotting.

        Args:
            theta_min: Minimum angle (degrees)
            theta_max: Maximum angle (degrees)
            num_points: Number of points to calculate

        Returns:
            Tuple of (theta_values, thrust_values)
        """
        if theta_min is None:
            theta_min = self.soil.phi + 1.0
        if theta_max is None:
            theta_max = 89.0

        theta_values = np.linspace(theta_min, theta_max, num_points)
        thrust_values = [self.calculate_thrust(theta) for theta in theta_values]

        return theta_values, np.array(thrust_values)


def render_calculation(
    soil: SoilProperties,
    wall: WallGeometry,
    surcharge: float = 0.0,
) -> dict:
    """Perform a complete trial wedge calculation with comparison to Coulomb's method.

    This function calculates the active earth pressure using both the trial
    wedge method and Coulomb's analytical method for comparison.

    Args:
        soil: Soil properties
        wall: Wall geometry
        surcharge: Uniform surcharge (kPa)

    Returns:
        Dictionary containing calculation results including input parameters,
        Coulomb Ka coefficient, and critical wedge results
    """
    # Input parameters
    gamma = soil.gamma  # kN/m³
    phi = soil.phi  # degrees
    c = soil.c  # kPa
    H = wall.H  # m
    beta = wall.beta  # degrees
    alpha = wall.alpha  # degrees
    delta = wall.delta  # degrees
    q = surcharge  # kPa

    # Convert to radians for calculations
    phi_rad = math.radians(phi)
    beta_rad = math.radians(beta)
    alpha_rad = math.radians(alpha)
    delta_rad = math.radians(delta)

    # Calculate Coulomb active earth pressure coefficient for comparison
    numerator = math.cos(phi_rad - beta_rad) ** 2
    term1 = math.sin(phi_rad + delta_rad) * math.sin(phi_rad - alpha_rad)
    term2 = math.cos(beta_rad + delta_rad) * math.cos(beta_rad - alpha_rad)
    if term2 > 0:
        sqrt_term = math.sqrt(term1 / term2) if term1 / term2 > 0 else 0
    else:
        sqrt_term = 0
    denominator = math.cos(beta_rad) ** 2 * math.cos(beta_rad + delta_rad) * (
        1 + sqrt_term
    ) ** 2
    if denominator > 0:
        K_a = numerator / denominator
    else:
        K_a = 0

    # Calculate active earth pressure (Coulomb)
    P_a_coulomb = 0.5 * gamma * H**2 * K_a

    # Perform trial wedge analysis
    analysis = TrialWedgeAnalysis(soil, wall, surcharge)
    critical = analysis.find_critical_wedge()

    return {
        "gamma": gamma,
        "phi": phi,
        "c": c,
        "H": H,
        "beta": beta,
        "alpha": alpha,
        "delta": delta,
        "K_a": K_a,
        "P_a_coulomb": P_a_coulomb,
        "critical_theta": critical.theta,
        "critical_weight": critical.weight,
        "critical_thrust": critical.thrust,
    }
