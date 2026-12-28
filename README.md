# Spring-Mass Physics Simulation

A 3D simulation of a ball hanging from a ceiling on a spring, written in Python with Web VPython. The ball starts off to the side with a sideways push, so it swings and bounces in 3D instead of moving straight up and down.

## What I used
- Python (Web VPython)
- Vector math (magnitudes, unit vectors, dot products)
- Numerical integration with the Euler-Cromer method
- Real-time 3D graphics and live graphing

## How it works
Each time step (0.01 s), the program:
1. Finds the spring's current length and stretch from the ball's position.
2. Calculates the spring force (Hooke's law) and gravity, and adds them to get the net force.
3. Splits the net force into a part parallel to the ball's momentum (changes its speed) and a part perpendicular to it (changes its direction).
4. Updates the momentum from the net force, then updates the position from the new momentum (Euler-Cromer method).
5. Redraws the spring, the force and momentum arrows, and adds a point to the graph.

The simulation runs for 10 seconds of simulated time.

## What you see
- **Orange ball** with a trail showing its path
- **Cyan spring** connecting the ball to the ceiling
- **Yellow arrow:** force parallel to the motion (speeding up or slowing down)
- **Red arrow:** force perpendicular to the motion (turning)
- **Green arrow:** the ball's momentum
- **Graph:** the ball's height (y-position) over time

## Settings
| Setting | Value |
| --- | --- |
| Ball mass | 0.03 kg |
| Spring relaxed length | 0.26 m |
| Spring stiffness | 1.8 N/m |
| Time step | 0.01 s |

## How to run it
1. Go to [glowscript.org](https://glowscript.org) and sign in.
2. Create a new program and paste in the code from `spring_simulation.py`.
3. Click **Run**, then click the 3D scene to start the motion.



## Demo
[Add a GIF or screenshot of the simulation running]
