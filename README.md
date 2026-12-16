# 3D Rigid Body Dynamics and Collisions

Final project for PHY 300 at DigiPen Institute of Technology Europe–Bilbao.

## Purpose

This project is a three-dimensional rigid body simulator written in Python without a physics engine.
The same RK4 integrator and state representation are used for free rotation and for collisions. The
simulator is used to:

- study the torque-free rotation of an ellipsoid and test the intermediate-axis theorem;
- detect and resolve frictionless collisions between two capsules;
- validate the results with conservation laws and the RK4 global convergence order.

The theory, methodology and discussion are in the technical report: [report/report.pdf](report/report.pdf).

## Python version

- Python 3.10 (course reference version)
- numpy 2.2.6
- matplotlib 3.10.9

The package versions are pinned in `requirements.txt`.

## Installation

Windows (PowerShell):

```powershell
git clone https://github.com/jahaniker/PHY300-FinalProj.git PHY300_Final_Project
cd PHY300_Final_Project
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python src/main.py --help
```

The last command checks that the imports work and shows the command-line options.

If PowerShell blocks the activation script, use the environment's interpreter directly by replacing
`python` with `.\.venv\Scripts\python.exe` in the commands after `python -m venv .venv`.

On macOS or Linux, replace the two environment commands with:

```bash
python3 -m venv .venv 
source .venv/bin/activate
```

## Running the experiments

To run the experiments use this commnads:

Experiment 1:
python src/main.py configs/axis_1_stable.cfg

Experiment 2:
python src/main.py configs/axis_2_unstable.cfg

Experiment 3:
python src/main.py configs/axis_3_stable.cfg

Experiment 4:
python src/main.py configs/capsule_collision_rotating.cfg

Experiment 5:
python src/main.py configs/capsule_collision_rotating_2.cfg

## Expected output

The `outputs/` folder is created automatically. `<animation_name>` is the name set in each
configuration file; for experiments 4 and 5 it is `capsule_collision_rotating` and
`capsule_collision_rotating_e0`.

## Limitations

- The Euler angles are singular when sin(theta) = 0. The equations are regularized near that point,
  which avoids a division by zero but does not remove the singularity.
- A large time step can make the simulator miss a collision (tunnelling).
- Only one collision is resolved per time step.
- The contact model applies one instantaneous, frictionless normal impulse at a single point. It does
  not solve sustained or resting contact, so small overlaps can appear when e = 0.
- For parallel capsules, the contact line is approximated by one representative point.
- Collisions between ellipsoids are not implemented.

## Repository structure

```text
README.md
requirements.txt
report.pdf           final technical report
configs/             configurations of the five experiments
src/
  main.py            entry point
  geometry/          meshes, rotations and contact geometry
  physics/           inertia, equations of motion, RK4, impulse and conserved quantities
  simulation/        initialization and time stepping
  visualization/     plots and animations
```

## Author

- **Name:** Iker Jahangir
- **Course:** PHY 300, DigiPen Institute of Technology Europe–Bilbao
- **Repository:** https://github.com/jahaniker/PHY300-FinalProj.git

The project is based on the starter template supplied with the course.