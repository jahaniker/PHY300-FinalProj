import matplotlib.pyplot as plt
import numpy as np


# -------------------------------------------
# Conserved quantities
# -------------------------------------------

def plot_conserved_quantities(results, output_dir):

    # Check which quantities are available
    first_data = next(iter(results.values()))

    has_energy_components = (
        "T_trans" in first_data and "T_rot" in first_data
    )

    has_linear_momentum = "P_total" in first_data

    # Determine the number of subplots
    nplots = 3 if has_linear_momentum else 2

    fig, axes = plt.subplots(
        nplots, 1, figsize=(9, 3.5*nplots)
    )

    for dt, data in results.items():

        # Total kinetic energy
        axes[0].plot(
            data["time"],
            data["T"],
            label=f"Total, dt = {dt}"
        )

        # Translational and rotational kinetic energy
        if has_energy_components:

            axes[0].plot(
                data["time"],
                data["T_trans"],
                "--",
                label=f"Translational, dt = {dt}"
            )

            axes[0].plot(
                data["time"],
                data["T_rot"],
                ":",
                label=f"Rotational, dt = {dt}"
            )

        # Angular momentum magnitude
        axes[1].plot(
            data["time"],
            data["L_norm"],
            label=f"dt = {dt}"
        )

        # Linear momentum components
        if has_linear_momentum:

            for i, component in enumerate(["x", "y", "z"]):

                axes[2].plot(
                    data["time"],
                    data["P_total"][:, i],
                    label=f"P{component}, dt = {dt}"
                )

    # Axis labels
    axes[0].set_ylabel("Kinetic energy (J)")
    axes[1].set_ylabel("Angular momentum (kg m²/s)")

    if has_linear_momentum:

        axes[2].set_ylabel("Linear momentum (kg m/s)")

    for ax in axes:

        ax.set_xlabel("Time (s)")
        ax.legend()
        ax.grid()

    fig.tight_layout()

    fig.savefig(
        output_dir / "conserved_quantities.png",
        dpi=300,
        bbox_inches="tight"
    )


# -------------------------------------------
# Conservation errors
# -------------------------------------------

def plot_conservation_errors(results, output_dir):

    # Check which quantities are available
    first_data = next(iter(results.values()))

    has_linear_momentum = "P_error" in first_data

    # Determine the number of subplots
    nplots = 3 if has_linear_momentum else 2

    fig, axes = plt.subplots(
        nplots, 1, figsize=(9, 3.5*nplots)
    )

    for dt, data in results.items():

        # Kinetic energy error
        axes[0].plot(
            data["time"],
            data["T_error"],
            label=f"dt = {dt}"
        )

        # Angular momentum magnitude error
        axes[1].plot(
            data["time"],
            data["L_error"],
            label=f"dt = {dt}"
        )

        # Linear momentum vector error
        if has_linear_momentum:

            axes[2].plot(
                data["time"],
                data["P_error"],
                label=f"dt = {dt}"
            )

    # Read the error types
    T_error_type = first_data.get("T_error_type", "Relative")
    L_error_type = first_data.get("L_error_type", "Relative")

    # Axis labels
    axes[0].set_ylabel(
        f"{T_error_type} energy error"
    )

    axes[1].set_ylabel(
        f"{L_error_type} angular momentum error"
    )

    if has_linear_momentum:

        P_error_type = first_data.get("P_error_type", "Relative")

        axes[2].set_ylabel(
            f"{P_error_type} linear momentum error"
        )

    for ax in axes:

        ax.set_xlabel("Time (s)")

        ax.ticklabel_format(
            axis="y", style="sci", scilimits=(0, 0)
        )

        ax.legend()
        ax.grid()

    fig.tight_layout()

    fig.savefig(
        output_dir / "conservation_errors.png",
        dpi=300,
        bbox_inches="tight"
    )


# -------------------------------------------
# RK4 global convergence
# -------------------------------------------

def plot_global_convergence(results, output_dir):
    raise NotImplementedError("Complete the create_ellipsoid function.")
    # # Extract time steps and global errors
    # dt_values = np.array(sorted(results.keys()))

    # global_errors = np.array([
    #     results[dt]["global_error"]
    #     for dt in dt_values
    # ])

    # # Compute logarithms
    # log_dt = ...
    # log_errors = ...

    # # Linear regression to estimate the convergence order
    # p, b = ...

    # # Compute the fitted curve
    # fitted_errors = ...

    # # Compute the theoretical fourth-order curve
    # theoretical_errors = ...

    # # Plot convergence results
    # fig, ax = plt.subplots(figsize=(8, 6))

    # ax.loglog(
    #     dt_values, global_errors, "o",
    #     label="Numerical error"
    # )

    # ax.loglog(
    #     dt_values, fitted_errors, "--",
    #     label=f"Linear fit (p = {p:.3f})"
    # )

    # ax.loglog(
    #     dt_values, theoretical_errors, ":",
    #     label="Theoretical order (p = 4)"
    # )

    # ax.set_xlabel("Time step (s)")
    # ax.set_ylabel("Global error (rad/s)")
    # ax.set_title("RK4 global convergence")

    # ax.legend()
    # ax.grid(True, which="both")

    # fig.tight_layout()

    # # Save the figure
    # fig.savefig(
    #     output_dir / "global_convergence.png",
    #     dpi=300,
    #     bbox_inches="tight"
    # )

    # print("Estimated global convergence order:", p)


# -------------------------------------------
# Angular momentum in the inertial frame
# -------------------------------------------

def plot_inertial_angular_momentum(results, output_dir):

    fig, axes = plt.subplots(3, 1, figsize=(9, 9))

    for dt, data in results.items():

        for i in range(3):

            axes[i].plot(
                data["time"],
                data["L_inertial"][:, i],
                label=f"dt = {dt}"
            )

    for i, ax in enumerate(axes):

        ax.set_ylabel(f"L{i+1} (kg m²/s)")
        ax.set_xlabel("Time (s)")
        ax.legend()
        ax.grid()

    fig.suptitle("Angular momentum in the inertial frame")

    fig.tight_layout()

    fig.savefig(
        output_dir / "inertial_angular_momentum.png",
        dpi=300,
        bbox_inches="tight"
    )


# -------------------------------------------
# Angular momentum vector error
# -------------------------------------------

def plot_inertial_angular_momentum_error(results, output_dir):

    fig, ax = plt.subplots(figsize=(9, 5))

    # Read the error type
    first_data = next(iter(results.values()))

    L_error_type = first_data.get("L_error_type", "Relative")

    for dt, data in results.items():

        ax.plot(
            data["time"],
            data["L_inertial_error"],
            label=f"dt = {dt}"
        )

    ax.set_xlabel("Time (s)")
    ax.set_ylabel(f"{L_error_type} vector error")
    ax.set_title("Angular momentum vector conservation")

    ax.ticklabel_format(
        axis="y", style="sci", scilimits=(0, 0)
    )

    ax.legend()
    ax.grid()

    fig.tight_layout()

    fig.savefig(
        output_dir / "inertial_angular_momentum_error.png",
        dpi=300,
        bbox_inches="tight"
    )