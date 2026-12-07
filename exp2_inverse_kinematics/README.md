# Experiment 2: Inverse Kinematics of xArm5 using ROS 2 (MoveIt)

## Objective

1. Move the end effector of the xArm5 to a desired position and orientation, and obtain the joint angles using inverse kinematics.
2. Track the end-effector coordinates relative to the robot base in real time using the ROS 2 TF tree.

## Theory

### Inverse kinematics

Forward kinematics (Experiment 1) finds the end-effector pose from known joint angles:

```
(θ1, θ2, θ3, θ4, θ5)  →  0T5  →  (x, y, z, orientation)
```

Inverse kinematics (IK) does the reverse. It finds the joint angles needed to reach a desired end-effector pose:

```
(x, y, z, orientation)  →  (θ1, θ2, θ3, θ4, θ5)
```

IK is harder than FK because:
- the equations are non-linear (sine and cosine of joint angles),
- a pose may have **more than one solution** (e.g. elbow-up / elbow-down),
- a pose may have **no solution** if it is outside the robot's workspace.

For the 5-DOF xArm5, the end effector cannot take every arbitrary orientation, because a full position + orientation needs 6 DOF.

### MoveIt and TF

- **MoveIt** solves IK numerically (KDL solver) when the interactive marker in RViz is dragged to a new pose, and plans a path to reach it.
- **TF (Transform) tree** keeps the transform between every robot frame. The script `tf_listener.py` reads the transform from `link_base` to `link5` every 0.1 s and prints the end-effector position (x, y, z in metres), and optionally the orientation as a quaternion (rx, ry, rz, rw).

## Procedure

### 1. Prerequisites

The `xarm_ros2` packages must be installed in the workspace:

- Workspace path: `~/dev_ws`
- Robot model: xArm5

### 2. Setup and sourcing

Source every new terminal opened during this lab:

```bash
source /opt/ros/humble/setup.bash
cd ~/dev_ws
source install/setup.bash
```

### 3. Launch the simulation (Terminal 1)

Start the fake MoveIt execution environment. This provides the TF data and RViz.

```bash
ros2 launch xarm_moveit_config xarm5_moveit_fake.launch.py add_gripper:=true
```

### 4. Run the TF listener (Terminal 2)

In a second sourced terminal, go to this folder and run:

```bash
python3 tf_listener.py
```

Output (home position):

```
[INFO] x = 0.207, y = 0.000, z = 0.112
```

To also show the orientation (quaternion):

```bash
python3 tf_listener.py --ros-args -p show_rotation:=true
```

```
[INFO] x = 0.207, y = 0.000, z = 0.112 | rx = 1.000, ry = 0.000, rz = 0.000, rw = 0.000
```

### 5. Move the robot (inverse kinematics)

1. In RViz, find the **interactive marker** (ball with arrows) at the tip of the robot.
2. **Change position:** drag the red, green and blue arrows. MoveIt solves IK for the new target.
3. **Change orientation:** drag the rings around the marker (run the listener with `show_rotation:=true` to see this).
4. In the **MotionPlanning** panel, click **Plan & Execute**.
5. Note the end-effector position from Terminal 2.
6. Note the joint angles found by IK, in a third sourced terminal:

   ```bash
   ros2 topic echo /joint_states --once
   ```

   The positions are in radians. Multiply by 180/π for degrees.

7. **Cross-check with Experiment 1:** enter these joint angles in `../exp1_forward_kinematics/fk.py`. It should give the same position (fk.py gives mm, the listener gives m).

### Troubleshooting

- **No output:** click **Plan & Execute** in RViz, or keep dragging the interactive marker.
- **Permission denied:** run `chmod +x tf_listener.py`.

## Code

[`tf_listener.py`](tf_listener.py): ROS 2 node that listens to the TF tree and prints the `link5` position relative to `link_base`.

## Observation

| Trial | Target (marker) position | Joint angles from IK, J1–J5 (deg) | Position from tf_listener (x, y, z) m | Position from fk.py (x, y, z) mm |
|-------|--------------------------|-----------------------------------|---------------------------------------|----------------------------------|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |

## Result

The xArm5 end effector was moved to the desired poses. MoveIt obtained the joint angles using inverse kinematics, and the end-effector coordinates were tracked using the ROS 2 TF tree.
