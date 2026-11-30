import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path
from configparser import ConfigParser
import argparse

# from simulation.initialization import initialize_body
# from simulation.collision_motion import simulate_rigid_bodies

# from geometry.rotations import compute_rotation_matrices

# from physics.conservation import (
#     compute_system_conserved_quantities,
#     angular_momentum_inertial,
#     absolute_error,
#     relative_error,
#     vector_relative_error
# )

# from visualization.plots import (
#     plot_conserved_quantities,
#     plot_conservation_errors,
#     plot_global_convergence,
#     plot_inertial_angular_momentum,
#     plot_inertial_angular_momentum_error
# )

# from visualization.renderer import animate_rigid_body

# for check implementations 

def main():
    print("Khalil TONTON")


# def main():

#     # ---------------------------------------
#     # Default configuration file
#     # ---------------------------------------

#     config_name = "axis_1_stable.cfg"

#     # ---------------------------------------
#     # Command-line arguments
#     # ---------------------------------------

#     # Create a parser to handle command-line arguments
#     parser = argparse.ArgumentParser(
#         description="3D rigid body simulator"
#     )

#     # Define an optional command-line argument to select the configuration file.
#     # If no argument is provided, use the default configuration file.
#     parser.add_argument(
#         "config",
#         type=Path,
#         nargs="?",
#         default=Path("configs") / config_name,
#         help="Path to the configuration file"
#     )

#     args = parser.parse_args()

#     # ---------------------------------------
#     # Read configuration file
#     # ---------------------------------------

#     project_dir = Path(__file__).resolve().parent.parent

#     config_path = args.config

#     # If the configuration file path is relative,
#     # convert it into an absolute path using the project directory.

#     if not config_path.is_absolute():

#         config_path = project_dir / config_path

#     config = ConfigParser()

#     if not config.read(config_path):

#         raise FileNotFoundError(config_path)

#     print("\nConfiguration:", config_path.name)

#     # ---------------------------------------
#     # Simulation parameters
#     # ---------------------------------------

#     nbodies = config.getint(
#         "Simulation", "number_of_bodies"
#     )

#     enable_collisions = config.getboolean(
#         "Simulation", "enable_collisions"
#     )

#     total_time = config.getfloat(
#         "Simulation", "total_time"
#     )

#     dt = config.getfloat(
#         "Simulation", "dt"
#     )

#     check_convergence = config.getboolean(
#         "Simulation", "check_convergence",
#         fallback=False
#     )

#     e = config.getfloat(
#         "Collision", "e",
#         fallback=1.0
#     )

#     # Check simulation parameters
#     if nbodies < 1:

#         raise ValueError(
#             "At least one body is required."
#         )

#     if dt <= 0 or total_time <= 0:

#         raise ValueError(
#             "Time parameters must be positive."
#         )

#     if not 0 <= e <= 1:

#         raise ValueError(
#             "Restitution must be between 0 and 1."
#         )

#     # Disable convergence analysis for collisions
#     if enable_collisions and check_convergence:

#         print(
#             "WARNING: RK4 convergence analysis is disabled "
#             "for collision experiments."
#         )

#         check_convergence = False

#     # ---------------------------------------
#     # Output directories
#     # ---------------------------------------

#     animation_name = config.get(
#         "Output", "animation_name"
#     )

#     output_dir = (
#         project_dir
#         / config.get("Output", "output_directory")
#         / animation_name
#     )

#     animation_dir = (
#         project_dir
#         / config.get("Output", "output_directory")
#         / config.get("Output", "animation_directory")
#     )

#     output_dir.mkdir(parents=True, exist_ok=True)
#     animation_dir.mkdir(parents=True, exist_ok=True)

#     show_plots = config.getboolean(
#         "Output", "show_plots"
#     )

#     save_animation = config.getboolean(
#         "Output", "save_animation"
#     )

#     # ---------------------------------------
#     # Visualization parameters
#     # ---------------------------------------

#     frame_step = config.getint(
#         "Visualization", "frame_step"
#     )

#     interval = config.getfloat(
#         "Visualization", "interval"
#     )

#     omega_scale = config.getfloat(
#         "Visualization", "omega_scale",
#         fallback=1.0
#     )

#     L_scale = config.getfloat(
#         "Visualization", "L_scale",
#         fallback=1.0
#     )

#     # ---------------------------------------
#     # Visualization options
#     # ---------------------------------------

#     show_body_axes = config.getboolean(
#         "Visualization", "show_body_axes",
#         fallback=True
#     )

#     show_tip_trajectories = config.getboolean(
#         "Visualization", "show_tip_trajectories",
#         fallback=True
#     )

#     show_CM_trajectories = config.getboolean(
#         "Visualization", "show_CM_trajectories",
#         fallback=True
#     )

#     show_omega = config.getboolean(
#         "Visualization", "show_omega",
#         fallback=True
#     )

#     show_L = config.getboolean(
#         "Visualization", "show_L",
#         fallback=True
#     )

#     if frame_step < 1 or interval <= 0:

#         raise ValueError(
#             "Invalid animation parameters."
#         )

#     # ---------------------------------------
#     # Visualization axis limits
#     # ---------------------------------------

#     automatic_axis_limits = config.getboolean(
#         "Visualization",
#         "automatic_axis_limits",
#         fallback=True
#     )

#     x_limits = tuple(
#         float(value) for value in
#         config.get(
#             "Visualization", "x_limits",
#             fallback="-5.0, 5.0"
#         ).split(",")
#     )

#     y_limits = tuple(
#         float(value) for value in
#         config.get(
#             "Visualization", "y_limits",
#             fallback="-5.0, 5.0"
#         ).split(",")
#     )

#     z_limits = tuple(
#         float(value) for value in
#         config.get(
#             "Visualization", "z_limits",
#             fallback="-5.0, 5.0"
#         ).split(",")
#     )

#     # Check manually specified axis limits
#     if not automatic_axis_limits:

#         for limits in [x_limits, y_limits, z_limits]:

#             if len(limits) != 2:

#                 raise ValueError(
#                     "Each axis must have two limits."
#                 )
#             # Check if any of the axis limits is not a finite number.
#             if not np.all(np.isfinite(limits)):

#                 raise ValueError(
#                     "Axis limits must be finite."
#                 )

#             if limits[0] >= limits[1]:

#                 raise ValueError(
#                     "The lower axis limit must be "
#                     "smaller than the upper limit."
#                 )

#     # ---------------------------------------
#     # Initialize rigid bodies
#     # ---------------------------------------

#     bodies = []
#     meshes = []
#     dimensions = []
#     collision_geometries = []

#     forces = []
#     torques = []

#     for j in range(nbodies):

#         section = f"Body{j+1}"

#         # Initialize rigid body
#         body, mesh, size, collision_geometry = (
#             initialize_body(config, section)
#         )

#         bodies.append(body)
#         meshes.append(mesh)
#         dimensions.append(size)

#         collision_geometries.append(
#             collision_geometry
#         )

#         # External force in the inertial frame
#         F = np.array([
#             float(value) for value in
#             config.get(section, "F").split(",")
#         ])

#         # External torque in the body frame
#         N = np.array([
#             float(value) for value in
#             config.get(section, "N").split(",")
#         ])

#         forces.append(F)
#         torques.append(N)

#         # Print body information
#         print(f"\nBody {j+1}")

#         print(
#             "Geometry:",
#             config.get(section, "geometry")
#         )

#         print("Mass:", body.mass)

#         print(
#             "Principal moments of inertia:",
#             np.diag(body.inertia)
#         )

#     # ---------------------------------------
#     # Convergence analysis
#     # ---------------------------------------

#     if check_convergence:

#         dt_values = [
#             float(value) for value in
#             config.get(
#                 "Simulation", "dt_values"
#             ).split(",")
#         ]

#         # Reference time step used to compute a high-accuracy numerical solution
#         # for the RK4 global convergence analysis.
#         # It must be much smaller than the time steps being tested.
#         dt_ref = config.getfloat(
#             "Simulation", "dt_ref"
#         )

#         if dt_ref <= 0 or any(
#             dt_i <= 0 for dt_i in dt_values
#         ):

#             raise ValueError(
#                 "Time steps must be positive."
#             )

#         if dt_ref >= min(dt_values):

#             raise ValueError(
#                 "Reference time step must be smaller "
#                 "than the convergence time steps."
#             )

#         # Compute reference solution
#         print("\nComputing reference solution...")

#         time_ref, states_ref = simulate_rigid_bodies(
#             bodies,
#             collision_geometries,
#             forces,
#             torques,
#             dt_ref,
#             total_time,
#             enable_collisions=False,
#             e=e
#         )

#     else:

#         dt_values = [dt]

#     # Include the time step used for the animation
#     simulation_dt_values = sorted(
#         set(dt_values + [dt]),
#         reverse=True
#     )

#     # ---------------------------------------
#     # Run simulations
#     # ---------------------------------------

#     results = {}

#     for dt_i in simulation_dt_values:

#         print(f"\nRunning simulation: dt = {dt_i}")

#         time, states = simulate_rigid_bodies(
#             bodies,
#             collision_geometries,
#             forces,
#             torques,
#             dt_i,
#             total_time,
#             enable_collisions,
#             e
#         )

#         # ---------------------------------------
#         # Conserved quantities
#         # ---------------------------------------

#         T_trans, T_rot, T_total, P_total, L_total = (
#             compute_system_conserved_quantities(
#                 bodies, states
#             )
#         )

#         L_norm = np.linalg.norm(
#             L_total, axis=1
#         )

#         # ---------------------------------------
#         # Kinetic energy error
#         # ---------------------------------------

#         if np.isclose(T_total[0], 0.0):

#             T_error = absolute_error(
#                 T_total, T_total[0]
#             )

#             T_error_type = "Absolute"

#         else:

#             T_error = relative_error(
#                 T_total, T_total[0]
#             )

#             T_error_type = "Relative"

#         # ---------------------------------------
#         # Linear momentum error
#         # ---------------------------------------

#         if np.isclose(
#             np.linalg.norm(P_total[0]), 0.0
#         ):

#             P_error = np.linalg.norm(
#                 P_total - P_total[0],
#                 axis=1
#             )

#             P_error_type = "Absolute"

#         else:

#             P_error = vector_relative_error(
#                 P_total, P_total[0]
#             )

#             P_error_type = "Relative"

#         # ---------------------------------------
#         # Angular momentum errors
#         # ---------------------------------------

#         if np.isclose(L_norm[0], 0.0):

#             L_error = absolute_error(
#                 L_norm, L_norm[0]
#             )

#             L_inertial_error = np.linalg.norm(
#                 L_total - L_total[0],
#                 axis=1
#             )

#             L_error_type = "Absolute"

#         else:

#             L_error = relative_error(
#                 L_norm, L_norm[0]
#             )

#             L_inertial_error = vector_relative_error(
#                 L_total, L_total[0]
#             )

#             L_error_type = "Relative"

#         # ---------------------------------------
#         # Store results
#         # ---------------------------------------

#         results[dt_i] = {

#             "time": time,
#             "states": states,

#             "T": T_total,
#             "T_trans": T_trans,
#             "T_rot": T_rot,

#             "P_total": P_total,

#             "L_norm": L_norm,
#             "L_inertial": L_total,

#             "T_error": T_error,
#             "P_error": P_error,
#             "L_error": L_error,
#             "L_inertial_error": L_inertial_error,

#             "T_error_type": T_error_type,
#             "P_error_type": P_error_type,
#             "L_error_type": L_error_type
#         }

#         # ---------------------------------------
#         # Global convergence error
#         # ---------------------------------------

#         if check_convergence:

#             if not np.isclose(
#                 time[-1], time_ref[-1]
#             ):

#                 raise ValueError(
#                     "The reference and numerical simulations "
#                     "must have the same final time."
#                 )

#             # Final angular velocities
#             omega_final = states[:, -1, 6:9]

#             omega_ref_final = states_ref[:, -1, 6:9]

#             # Maximum angular velocity error among all bodies
#             global_error = np.max(
#                 np.linalg.norm(
#                     omega_final - omega_ref_final,
#                     axis=1
#                 )
#             )

#             results[dt_i]["global_error"] = (
#                 global_error
#             )

#             print("Global error:", global_error)

#     # ---------------------------------------
#     # Select simulation for the animation
#     # ---------------------------------------

#     data = results[dt]

#     time = data["time"]
#     states = data["states"]

#     # ---------------------------------------
#     # Print simulation results
#     # ---------------------------------------

#     print("\nSIMULATION RESULTS")

#     print("Number of rigid bodies:", nbodies)
#     print("Number of time steps:", len(time)-1)
#     print("Final time:", time[-1])

#     for j in range(nbodies):

#         print(f"\nBody {j+1}:")

#         print(
#             "Final position:",
#             states[j, -1, 0:3]
#         )

#         print(
#             "Final velocity:",
#             states[j, -1, 3:6]
#         )

#         print(
#             "Final angular velocity:",
#             states[j, -1, 6:9]
#         )

#     # ---------------------------------------
#     # Print conservation results
#     # ---------------------------------------

#     print("\nCONSERVATION LAWS")

#     print("\nKinetic energy:")

#     print("Initial:", data["T"][0])
#     print("Final:", data["T"][-1])

#     print(
#         data["T_error_type"],
#         "maximum deviation:",
#         np.max(data["T_error"])
#     )

#     print("\nLinear momentum:")

#     print("Initial:", data["P_total"][0])
#     print("Final:", data["P_total"][-1])

#     print(
#         data["P_error_type"],
#         "maximum deviation:",
#         np.max(data["P_error"])
#     )

#     print("\nAngular momentum:")

#     print("Initial:", data["L_inertial"][0])
#     print("Final:", data["L_inertial"][-1])

#     print(
#         data["L_error_type"],
#         "maximum magnitude deviation:",
#         np.max(data["L_error"])
#     )

#     print(
#         data["L_error_type"],
#         "maximum vector deviation:",
#         np.max(data["L_inertial_error"])
#     )

#     print("\nKinetic energy distribution:")

#     print(
#         "Initial translational:",
#         data["T_trans"][0]
#     )

#     print(
#         "Final translational:",
#         data["T_trans"][-1]
#     )

#     print(
#         "Initial rotational:",
#         data["T_rot"][0]
#     )

#     print(
#         "Final rotational:",
#         data["T_rot"][-1]
#     )

#     # ---------------------------------------
#     # Conservation plots
#     # ---------------------------------------

#     plot_conserved_quantities(
#         results, output_dir
#     )

#     plot_conservation_errors(
#         results, output_dir
#     )

#     plot_inertial_angular_momentum(
#         results, output_dir
#     )

#     plot_inertial_angular_momentum_error(
#         results, output_dir
#     )

#     # ---------------------------------------
#     # Convergence plot
#     # ---------------------------------------

#     if check_convergence:

#         convergence_results = {
#             dt_i: results[dt_i]
#             for dt_i in dt_values
#         }

#         valid_results = (
#             len(convergence_results) >= 2
#             and all(
#                 np.isfinite(data_i["global_error"])
#                 and data_i["global_error"] > 0
#                 for data_i in convergence_results.values()
#             )
#         )

#         if valid_results:

#             plot_global_convergence(
#                 convergence_results,
#                 output_dir
#             )

#         else:

#             print(
#                 "WARNING: Insufficient valid positive errors "
#                 "for logarithmic convergence analysis."
#             )

#     # ---------------------------------------
#     # Prepare the animation
#     # ---------------------------------------

#     if show_plots or save_animation:

#         positions = []
#         lambda_matrices = []
#         omega_inertial = []
#         L_inertial = []

#         for j in range(nbodies):

#             # Extract body trajectories
#             positions_j = states[j, :, 0:3]

#             angular_velocities_j = states[j, :, 6:9]

#             euler_angles_j = states[j, :, 9:12]

#             # Compute rotation matrices
#             lambda_j = compute_rotation_matrices(
#                 euler_angles_j
#             )

#             # Allocate arrays
#             omega_j = np.zeros_like(
#                 angular_velocities_j
#             )

#             L_j = np.zeros_like(
#                 angular_velocities_j
#             )

#             # Transform vectors into the inertial frame
#             for i in range(len(time)):

#                 omega_j[i] = (
#                     lambda_j[i].T
#                     @ angular_velocities_j[i]
#                 )

#                 L_j[i] = angular_momentum_inertial(
#                     bodies[j].inertia,
#                     angular_velocities_j[i],
#                     lambda_j[i]
#                 )

#             positions.append(positions_j)

#             lambda_matrices.append(lambda_j)

#             omega_inertial.append(omega_j)

#             L_inertial.append(L_j)

#         # Principal axis dimensions
#         a, b, c = zip(*dimensions)

#         # ---------------------------------------
#         # Animate rigid bodies
#         # ---------------------------------------

#         anim = animate_rigid_body(
#             mesh=meshes,
#             position=positions,
#             time=time,
#             lambda_matrices=lambda_matrices,
#             a=a,
#             b=b,
#             c=c,
#             omega_inertial=omega_inertial,
#             L_inertial=L_inertial,
#             omega_scale=omega_scale,
#             L_scale=L_scale,
#             frame_step=frame_step,
#             interval=interval,
#             show_body_axes=show_body_axes,
#             show_tip_trajectories=show_tip_trajectories,
#             show_CM_trajectories=show_CM_trajectories,
#             show_omega=show_omega,
#             show_L=show_L,
#             automatic_axis_limits=automatic_axis_limits,
#             x_limits=x_limits,
#             y_limits=y_limits,
#             z_limits=z_limits
#         )

#     # ---------------------------------------
#     # Display plots and animation
#     # ---------------------------------------

#     if show_plots:

#         plt.show()

#     # ---------------------------------------
#     # Save GIF
#     # ---------------------------------------

#     if save_animation:

#         animation_path = (
#             animation_dir / f"{animation_name}.gif"
#         )

#         print("\nSaving animation...")

#         anim.save(
#             animation_path,
#             writer="pillow",
#             fps=1000/interval,
#             dpi=100
#         )

#         print(
#             "Animation saved:",
#             animation_path
#         )

#     # ---------------------------------------
#     # Finish execution
#     # ---------------------------------------

#     plt.close("all")

#     print("\nResults saved in:", output_dir)

#     print("Simulation finished.")

# Execute the main() function only when this file is run directly,
# not when it is imported as a module into another Python file.
if __name__ == "__main__":
    main()