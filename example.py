#!/usr/bin/env python3
"""
Trial Wedge Analysis Example

This script demonstrates the use of the trial wedge method for
calculating lateral earth pressure on retaining walls using
handcalcs for formatted engineering calculations.
"""

import math

import matplotlib.pyplot as plt
import numpy as np

# Import handcalcs only when available (works best in Jupyter notebooks)
try:
    import handcalcs.render
    from handcalcs import handcalc
    HANDCALCS_AVAILABLE = True
except (ImportError, NameError):
    HANDCALCS_AVAILABLE = False


def trial_wedge_example():
    """Run a complete trial wedge analysis example with handcalcs rendering."""

    print("=" * 60)
    print("TRIAL WEDGE ANALYSIS FOR RETAINING WALL")
    print("=" * 60)
    print()

    # =========================================================================
    # INPUT PARAMETERS
    # =========================================================================
    print("INPUT PARAMETERS")
    print("-" * 40)

    # Soil properties
    gamma = 18.0  # Unit weight of soil (kN/m³)
    phi = 30.0  # Angle of internal friction (degrees)
    c = 0.0  # Cohesion (kPa) - assuming cohesionless soil

    # Wall geometry
    H = 5.0  # Height of wall (m)
    beta = 0.0  # Wall inclination from vertical (degrees)
    alpha = 0.0  # Backfill slope angle (degrees)
    delta = 20.0  # Wall friction angle (degrees)

    # Surcharge
    q = 10.0  # Uniform surcharge (kPa)

    print(f"Soil unit weight (γ): {gamma} kN/m³")
    print(f"Friction angle (φ): {phi}°")
    print(f"Cohesion (c): {c} kPa")
    print(f"Wall height (H): {H} m")
    print(f"Wall inclination (β): {beta}°")
    print(f"Backfill slope (α): {alpha}°")
    print(f"Wall friction (δ): {delta}°")
    print(f"Surcharge (q): {q} kPa")
    print()

    # =========================================================================
    # TRIAL WEDGE ANALYSIS
    # =========================================================================
    print("TRIAL WEDGE ANALYSIS")
    print("-" * 40)

    # Convert angles to radians
    phi_rad = math.radians(phi)
    delta_rad = math.radians(delta)
    beta_rad = math.radians(beta)
    alpha_rad = math.radians(alpha)

    # Define range of trial angles
    # The critical angle is typically between φ and 90°
    theta_min = phi + 1.0
    theta_max = 89.0
    num_trials = 50

    theta_values = np.linspace(theta_min, theta_max, num_trials)
    thrust_values = []
    weight_values = []

    print(f"Analyzing {num_trials} trial wedges from θ = {theta_min}° to {theta_max}°")
    print()

    for theta in theta_values:
        theta_rad = math.radians(theta)

        # Calculate wedge geometry
        # For simple vertical wall with horizontal backfill
        B = H / math.tan(theta_rad)  # Base width of wedge
        area = 0.5 * H * B  # Area of wedge

        # Weight of wedge
        W = gamma * area

        # Add surcharge contribution
        W_total = W + q * B

        weight_values.append(W_total)

        # Calculate thrust using force polygon
        # P = W * sin(θ - φ) / cos(θ - φ - δ - β)
        num_angle = theta_rad - phi_rad
        den_angle = theta_rad - phi_rad - delta_rad - beta_rad

        if abs(math.cos(den_angle)) > 0.001:
            P = W_total * math.sin(num_angle) / math.cos(den_angle)
        else:
            P = 0.0

        thrust_values.append(max(P, 0.0))

    thrust_values = np.array(thrust_values)
    weight_values = np.array(weight_values)

    # Find critical wedge
    max_idx = np.argmax(thrust_values)
    theta_critical = theta_values[max_idx]
    P_max = thrust_values[max_idx]
    W_critical = weight_values[max_idx]

    print("RESULTS")
    print("-" * 40)
    print(f"Critical failure angle (θ_cr): {theta_critical:.2f}°")
    print(f"Weight of critical wedge (W): {W_critical:.2f} kN/m")
    print(f"Maximum lateral thrust (P_a): {P_max:.2f} kN/m")
    print()

    # =========================================================================
    # COULOMB COMPARISON
    # =========================================================================
    print("COMPARISON WITH COULOMB'S METHOD")
    print("-" * 40)

    # Coulomb active earth pressure coefficient
    numerator = math.cos(phi_rad - beta_rad) ** 2
    term1 = math.sin(phi_rad + delta_rad) * math.sin(phi_rad - alpha_rad)
    term2 = math.cos(beta_rad + delta_rad) * math.cos(beta_rad - alpha_rad)
    if term2 > 0 and term1 / term2 > 0:
        sqrt_term = math.sqrt(term1 / term2)
    else:
        sqrt_term = 0
    denominator = math.cos(beta_rad) ** 2 * math.cos(beta_rad + delta_rad) * (
        1 + sqrt_term
    ) ** 2
    if denominator > 0:
        K_a = numerator / denominator
    else:
        K_a = 0.33  # Default value

    # Coulomb active pressure (without surcharge)
    P_a_coulomb_soil = 0.5 * gamma * H**2 * K_a

    # Add surcharge effect
    P_a_coulomb_surcharge = K_a * q * H

    P_a_coulomb_total = P_a_coulomb_soil + P_a_coulomb_surcharge

    print(f"Coulomb K_a: {K_a:.4f}")
    print(f"Coulomb P_a (soil): {P_a_coulomb_soil:.2f} kN/m")
    print(f"Coulomb P_a (surcharge): {P_a_coulomb_surcharge:.2f} kN/m")
    print(f"Coulomb P_a (total): {P_a_coulomb_total:.2f} kN/m")
    print()
    print(f"Trial Wedge P_a: {P_max:.2f} kN/m")
    print(f"Difference: {abs(P_max - P_a_coulomb_total):.2f} kN/m ({abs(P_max - P_a_coulomb_total) / P_a_coulomb_total * 100:.1f}%)")
    print()

    # =========================================================================
    # PLOTTING
    # =========================================================================
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # Plot 1: Thrust vs. Failure Angle
    ax1 = axes[0]
    ax1.plot(theta_values, thrust_values, "b-", linewidth=2, label="Lateral Thrust")
    ax1.axvline(
        x=theta_critical, color="r", linestyle="--", label=f"Critical θ = {theta_critical:.1f}°"
    )
    ax1.axhline(
        y=P_max, color="g", linestyle=":", alpha=0.7, label=f"P_max = {P_max:.1f} kN/m"
    )
    ax1.set_xlabel("Failure Plane Angle θ (degrees)", fontsize=12)
    ax1.set_ylabel("Lateral Thrust P (kN/m)", fontsize=12)
    ax1.set_title("Trial Wedge Analysis: Thrust vs. Failure Angle", fontsize=14)
    ax1.legend(loc="best")
    ax1.grid(True, alpha=0.3)
    ax1.set_xlim([theta_min, theta_max])

    # Plot 2: Wedge Geometry
    ax2 = axes[1]

    # Draw wall
    wall_x = [0, 0]
    wall_y = [0, H]
    ax2.plot(wall_x, wall_y, "k-", linewidth=4, label="Retaining Wall")

    # Draw critical failure wedge
    B_critical = H / math.tan(math.radians(theta_critical))
    wedge_x = [0, B_critical, 0, 0]
    wedge_y = [0, 0, H, 0]
    ax2.fill(wedge_x, wedge_y, alpha=0.3, color="orange", label="Critical Wedge")
    ax2.plot(wedge_x, wedge_y, "r-", linewidth=2)

    # Draw a few other trial wedges for comparison
    for theta in [40, 50, 70]:
        if theta_min < theta < theta_max:
            B_trial = H / math.tan(math.radians(theta))
            ax2.plot([0, B_trial], [H, 0], "--", alpha=0.4, label=f"θ = {theta}°")

    ax2.set_xlabel("Distance from Wall (m)", fontsize=12)
    ax2.set_ylabel("Height (m)", fontsize=12)
    ax2.set_title("Trial Wedge Geometry", fontsize=14)
    ax2.legend(loc="best")
    ax2.grid(True, alpha=0.3)
    ax2.set_aspect("equal")
    ax2.set_xlim([-1, max(B_critical, 10) + 1])
    ax2.set_ylim([-0.5, H + 1])

    plt.tight_layout()
    plt.savefig("trial_wedge_analysis.png", dpi=150, bbox_inches="tight")
    print("Plot saved as 'trial_wedge_analysis.png'")

    plt.show()

    return {
        "theta_critical": theta_critical,
        "P_max": P_max,
        "K_a": K_a,
        "P_a_coulomb": P_a_coulomb_total,
    }


def handcalcs_demonstration():
    """Demonstrate handcalcs rendering of trial wedge calculations."""

    print()
    print("=" * 60)
    print("HANDCALCS DEMONSTRATION")
    print("=" * 60)
    print()

    if not HANDCALCS_AVAILABLE:
        print("Note: handcalcs is designed for use in Jupyter notebooks.")
        print("To see formatted engineering calculations, please use:")
        print("  jupyter notebook trial_wedge_analysis.ipynb")
        print()
        print("In Jupyter, handcalcs renders calculations like:")
        print("  θ_rad = θ × π / 180")
        print("  B = H / tan(θ_rad)")
        print("  A = 0.5 × H × B")
        print("  W = γ × A")
        print()
        return

    print("The following shows how handcalcs can render calculations:")
    print()

    # Using handcalcs %%render magic in Jupyter or the decorator
    @handcalc()
    def calculate_wedge_weight(gamma, H, theta):
        """Calculate wedge weight with handcalcs rendering."""
        theta_rad = theta * 3.14159 / 180  # Convert to radians
        B = H / math.tan(theta_rad)  # Base width
        A = 0.5 * H * B  # Area of triangle
        W = gamma * A  # Weight of wedge
        return W

    @handcalc()
    def calculate_coulomb_ka(phi, delta, beta, alpha):
        """Calculate Coulomb Ka with handcalcs rendering."""
        # Convert to radians
        phi_r = phi * 3.14159 / 180
        delta_r = delta * 3.14159 / 180
        beta_r = beta * 3.14159 / 180
        alpha_r = alpha * 3.14159 / 180

        # Numerator
        num = (math.cos(phi_r - beta_r)) ** 2

        # Denominator components
        sin_term = math.sin(phi_r + delta_r) * math.sin(phi_r - alpha_r)
        cos_term = math.cos(beta_r + delta_r) * math.cos(beta_r - alpha_r)

        if cos_term > 0 and sin_term / cos_term > 0:
            sqrt_val = math.sqrt(sin_term / cos_term)
        else:
            sqrt_val = 0

        den = (
            (math.cos(beta_r)) ** 2
            * math.cos(beta_r + delta_r)
            * (1 + sqrt_val) ** 2
        )

        if den > 0:
            K_a = num / den
        else:
            K_a = 0.33

        return K_a

    # Example calculations
    gamma = 18.0  # kN/m³
    H = 5.0  # m
    theta = 60.0  # degrees
    phi = 30.0  # degrees
    delta = 20.0  # degrees
    beta = 0.0  # degrees
    alpha = 0.0  # degrees

    print("Example 1: Wedge Weight Calculation")
    print("-" * 40)
    latex_W, W = calculate_wedge_weight(gamma, H, theta)
    print(f"LaTeX output available: {len(latex_W)} characters")
    print(f"Wedge weight W = {W:.2f} kN/m")
    print()

    print("Example 2: Coulomb Ka Calculation")
    print("-" * 40)
    latex_Ka, K_a = calculate_coulomb_ka(phi, delta, beta, alpha)
    print(f"LaTeX output available: {len(latex_Ka)} characters")
    print(f"Coulomb K_a = {K_a:.4f}")
    print()

    print("Note: In a Jupyter notebook, the LaTeX would render as formatted equations.")
    print("For full handcalcs rendering, use the Jupyter notebook version of this example.")


if __name__ == "__main__":
    results = trial_wedge_example()
    handcalcs_demonstration()
