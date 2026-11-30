import numpy as np
import matplotlib.pyplot as plt

from matplotlib.animation import FuncAnimation
from geometry.transforms import transform_mesh


def animate_rigid_body(
    mesh, position, time, lambda_matrices,
    a, b, c, omega_inertial, L_inertial,
    omega_scale=1.0,
    L_scale=1.0,
    frame_step=1,
    interval=25,
    show_body_axes=True,
    show_tip_trajectories=True,
    show_CM_trajectories=True,
    show_omega=True,
    show_L=True,
    automatic_axis_limits=True,
    x_limits=(-5.0, 5.0),
    y_limits=(-5.0, 5.0),
    z_limits=(-5.0, 5.0)
):

    # ---------------------------------------
    # Convert single-body inputs to lists
    # ---------------------------------------

    if isinstance(mesh, tuple):

        meshes = [mesh]
        positions = [position]
        rotation_matrices = [lambda_matrices]

        dimensions = [(a, b, c)]

        omegas = [omega_inertial]
        angular_momenta = [L_inertial]

    else:

        meshes = mesh
        positions = list(position)
        rotation_matrices = lambda_matrices

        dimensions = list(zip(a, b, c))

        omegas = omega_inertial
        angular_momenta = L_inertial

    nbodies = len(meshes)

    # Convert constant positions into position trajectories
    for j in range(nbodies):

        positions[j] = np.asarray(positions[j])

        if positions[j].ndim == 1:

            positions[j] = np.tile(
                positions[j], (len(time), 1)
            )

    # ---------------------------------------
    # Geometry computation
    # ---------------------------------------

    # Store the principal axis tip trajectories
    tip_trajectories = np.zeros(
        (nbodies, len(time), 3, 3)
    )

    for j in range(nbodies):

        aj, bj, cj = dimensions[j]

        # Principal axis tips in the body frame
        tips_body = np.diag([aj, bj, cj])

        for i in range(len(time)):

            for k in range(3):

                tip_trajectories[j, i, k] = (
                    rotation_matrices[j][i].T
                    @ tips_body[k]
                    + positions[j][i]
                )

    # ---------------------------------------
    # Animation initialization
    # ---------------------------------------

    fig = plt.figure(figsize=(8, 8))
    ax = fig.add_subplot(111, projection="3d")

    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")

    # ---------------------------------------
    # Visualization limits
    # ---------------------------------------

    if automatic_axis_limits:

        lower_limits = []
        upper_limits = []

        for j in range(nbodies):

            X, Y, Z = meshes[j]

            # Maximum distance from the center of mass
            radius = np.max(
                np.sqrt(X**2 + Y**2 + Z**2)
            )

            # Maximum extent of angular velocity vector
            omega_extent = np.max(
                np.linalg.norm(omegas[j], axis=1)
            ) * abs(omega_scale)

            # Maximum extent of angular momentum vector
            L_extent = np.max(
                np.linalg.norm(angular_momenta[j], axis=1)
            ) * abs(L_scale)

            # Include only visible graphical elements
            extent = radius

            if show_omega:

                extent = max(extent, omega_extent)

            if show_L:

                extent = max(extent, L_extent)

            if show_body_axes or show_tip_trajectories:

                extent = max(extent, *dimensions[j])

            lower_limits.append(
                np.min(positions[j], axis=0) - extent
            )

            upper_limits.append(
                np.max(positions[j], axis=0) + extent
            )

        # Compute global limits
        lower = np.min(lower_limits, axis=0)
        upper = np.max(upper_limits, axis=0)

        center = (upper + lower)/2

        # Include an additional 10% margin
        half_range = 1.1*np.max(upper - lower)/2

        x_limits = (
            center[0] - half_range,
            center[0] + half_range
        )

        y_limits = (
            center[1] - half_range,
            center[1] + half_range
        )

        z_limits = (
            center[2] - half_range,
            center[2] + half_range
        )

    # Set automatic or manually specified limits
    ax.set_xlim(*x_limits)
    ax.set_ylim(*y_limits)
    ax.set_zlim(*z_limits)

    # Preserve physical proportions
    ax.set_box_aspect([
        x_limits[1] - x_limits[0],
        y_limits[1] - y_limits[0],
        z_limits[1] - z_limits[0]
    ])

    # ---------------------------------------
    # Initialize graphical elements
    # ---------------------------------------

    surfaces = []

    axes_lines = []
    tip_points = []
    tip_lines = []

    omega_lines = []
    L_lines = []

    CM_points = []
    CM_lines = []

    body_colors = [
        "lightblue",
        "lightgreen",
        "lightcoral",
        "khaki",
        "plum"
    ]

    axis_colors = ["red", "green", "blue"]

    for j in range(nbodies):

        color = body_colors[j % len(body_colors)]

        # Transform the initial geometry
        X, Y, Z = transform_mesh(
            meshes[j],
            rotation_matrices[j][0],
            positions[j][0]
        )

        # Draw the initial surface
        surface = ax.plot_surface(
            X, Y, Z,
            color=color,
            edgecolor="gray",
            linewidth=0.3,
            alpha=0.5
        )

        surfaces.append(surface)

        # Initialize principal axes, tips and trajectories
        body_axes = []
        body_tips = []
        body_trajectories = []

        for k in range(3):

            # Principal axis
            axis_line, = ax.plot(
                [], [], [],
                color=axis_colors[k],
                linewidth=2,
                label=f"Axis {k+1}" if j == 0 else None
            )

            # Principal axis tip
            tip_point, = ax.plot(
                [], [], [],
                color=axis_colors[k],
                marker="o",
                linestyle="None"
            )

            # Principal axis tip trajectory
            tip_line, = ax.plot(
                [], [], [],
                color=axis_colors[k],
                linewidth=1
            )

            body_axes.append(axis_line)
            body_tips.append(tip_point)
            body_trajectories.append(tip_line)

        axes_lines.append(body_axes)
        tip_points.append(body_tips)
        tip_lines.append(body_trajectories)

        # Initialize the angular velocity vector
        omega_line, = ax.plot(
            [], [], [],
            color="orange",
            linewidth=3,
            label=r"$\omega$" if j == 0 else None
        )

        omega_lines.append(omega_line)

        # Initialize the angular momentum vector
        L_line, = ax.plot(
            [], [], [],
            color="purple",
            linewidth=3,
            label=r"$L$" if j == 0 else None
        )

        L_lines.append(L_line)

        # Initialize the center of mass
        CM_point, = ax.plot(
            [], [], [], "ko"
        )

        CM_points.append(CM_point)

        # Initialize the center of mass trajectory
        CM_line, = ax.plot(
            [], [], [],
            "k--",
            linewidth=1,
            label="CM trajectory" if j == 0 else None
        )

        CM_lines.append(CM_line)

        # ---------------------------------------
        # Set the visibility of graphical elements
        # ---------------------------------------

        for k in range(3):

            axes_lines[j][k].set_visible(
                show_body_axes
            )

            tip_points[j][k].set_visible(
                show_body_axes
            )

            tip_lines[j][k].set_visible(
                show_tip_trajectories
            )

        CM_lines[j].set_visible(
            show_CM_trajectories
        )

        omega_lines[j].set_visible(
            show_omega
        )

        L_lines[j].set_visible(
            show_L
        )

    # ---------------------------------------
    # Initialize the legend
    # ---------------------------------------

    # Include only visible graphical elements
    handles, labels = ax.get_legend_handles_labels()

    visible_handles = []
    visible_labels = []

    for handle, label in zip(handles, labels):

        if handle.get_visible():

            visible_handles.append(handle)
            visible_labels.append(label)

    if visible_handles:

        ax.legend(visible_handles, visible_labels)

    # ---------------------------------------
    # Animation update
    # ---------------------------------------

    def update(i):

        for j in range(nbodies):

            # Current center of mass position
            R = positions[j][i]

            color = body_colors[j % len(body_colors)]

            # Transform the geometry to the inertial frame
            X, Y, Z = transform_mesh(
                meshes[j],
                rotation_matrices[j][i],
                R
            )

            # Remove the previous surface
            surfaces[j].remove()

            # Draw the updated surface
            surfaces[j] = ax.plot_surface(
                X, Y, Z,
                color=color,
                edgecolor="gray",
                linewidth=0.3,
                alpha=0.5
            )

            # Update principal axes and tip trajectories
            for k in range(3):

                tip = tip_trajectories[j, i, k]

                # Update the principal axis
                axes_lines[j][k].set_data_3d(
                    [R[0], tip[0]],
                    [R[1], tip[1]],
                    [R[2], tip[2]]
                )

                # Update the principal axis tip
                tip_points[j][k].set_data_3d(
                    [tip[0]],
                    [tip[1]],
                    [tip[2]]
                )

                # Update the principal axis tip trajectory
                tip_lines[j][k].set_data_3d(
                    tip_trajectories[j, :i+1, k, 0],
                    tip_trajectories[j, :i+1, k, 1],
                    tip_trajectories[j, :i+1, k, 2]
                )

            # Compute the endpoints of the scaled vectors
            omega_tip = R + omega_scale*omegas[j][i]

            L_tip = R + L_scale*angular_momenta[j][i]

            # Update the angular velocity vector
            omega_lines[j].set_data_3d(
                [R[0], omega_tip[0]],
                [R[1], omega_tip[1]],
                [R[2], omega_tip[2]]
            )

            # Update the angular momentum vector
            L_lines[j].set_data_3d(
                [R[0], L_tip[0]],
                [R[1], L_tip[1]],
                [R[2], L_tip[2]]
            )

            # Update the center of mass
            CM_points[j].set_data_3d(
                [R[0]],
                [R[1]],
                [R[2]]
            )

            # Update the center of mass trajectory
            CM_lines[j].set_data_3d(
                positions[j][:i+1, 0],
                positions[j][:i+1, 1],
                positions[j][:i+1, 2]
            )

        # Update the simulation time
        ax.set_title(f"Time = {time[i]:.2f} s")

        # Close all figures when the animation finishes
        # Do not close figures while saving the animation
        if i == len(time) - 1:

            if not fig.canvas.is_saving():

                plt.close("all")

    # ---------------------------------------
    # Create animation
    # ---------------------------------------

    frames = list(
        range(0, len(time), frame_step)
    )

    # Include the final simulation state
    if frames[-1] != len(time) - 1:

        frames.append(len(time) - 1)

    anim = FuncAnimation(
        fig,
        update,
        frames=frames,
        interval=interval,
        blit=False,
        repeat=False
    )

    return anim