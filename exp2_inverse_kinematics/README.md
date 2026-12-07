# Experiment 2: Inverse Kinematics

*Lab record: Exercise No. 2*

## Aim

To determine the inverse kinematics of the xArm5 Lite robot.

## Theory

Inverse kinematics (IK) determines the joint variables (θ, d) needed for a robot's end effector to reach a desired position and orientation.

- **Forward kinematics** maps joint space to Cartesian space. This mapping is one-to-one: each set of joint variables gives a unique Cartesian pose.
- **Inverse kinematics** is the reverse mapping, from Cartesian space to joint space. It is needed because tasks are usually described in Cartesian space (e.g. a straight-line path), while the robot is controlled through its joint variables.
- The IK mapping is usually **one-to-many**: several joint configurations can reach the same pose, and one valid configuration has to be chosen. At **singularities** there may be infinitely many solutions.
- Not every mathematical solution is physically possible, because of the robot's **joint limits**.
- For some manipulators a closed-form solution does not exist. Robots with a 3-DOF wrist with intersecting axes can split IK into wrist position (3 joints) and wrist orientation (3 joints), which gives a closed-form solution.
- When no closed-form solution is available, **numerical methods** are used. MoveIt, used in this experiment, solves IK numerically.
- A robot is **redundant** if it has more DOF than the task needs (e.g. a 7-DOF arm in 6-DOF space). Redundancy helps in avoiding obstacles.
- IK can be solved by geometric, trigonometric or algebraic methods. Once one joint variable is found, the manipulator can be treated as a system with one less DOF, and the process is repeated until all joint variables are found.

In this experiment, the xArm5 is moved in MoveIt by dragging its end effector to a target pose. MoveIt computes the joint values by IK, and the ROS 2 TF listener prints the resulting end-effector position.

## Procedure

1. Prepare the workspace. The ROS 2 packages for the xArm5 robot and its MoveIt configuration must already be installed in `~/dev_ws`.
2. Open a new terminal and source the ROS 2 environment and the workspace:

   ```bash
   source /opt/ros/humble/setup.bash
   cd ~/dev_ws
   source install/setup.bash
   ```

3. Launch the xArm5 simulation using the MoveIt fake execution setup. This opens RViz and provides the TF data.

   ```bash
   ros2 launch xarm_moveit_config xarm5_moveit_fake.launch.py add_gripper:=true
   ```

4. Open a second terminal, source the environment again (step 2), and open the Python file for the TF listener ([`tf_listener.py`](tf_listener.py)).
5. Run the TF listener script to view the live Cartesian position of the end effector:

   ```bash
   python3 tf_listener.py
   ```

   Output at the home position:

   ```
   [INFO] x = 0.207, y = 0.000, z = 0.112
   ```

   To also see the orientation (quaternion):

   ```bash
   python3 tf_listener.py --ros-args -p show_rotation:=true
   ```

6. Switch to the RViz window and find the **interactive marker** (ball with arrows) at the robot's end effector.
7. Move the robot by dragging the arrows of the marker, then click **Plan & Execute** in the MotionPlanning panel. Note the joint values for the current position and observe how the values in the TF listener terminal update.

   The joint values can be read in a third sourced terminal (in radians; multiply by 180/π for degrees):

   ```bash
   ros2 topic echo /joint_states --once
   ```

**Troubleshooting**
- No output: click **Plan & Execute** in RViz, or keep dragging the interactive marker.
- Permission denied: run `chmod +x tf_listener.py`.

## Code

[`tf_listener.py`](tf_listener.py): ROS 2 node that listens to the TF tree and prints the position of `link5` relative to `link_base`, every 0.1 s.

## Observation

Take a screenshot of the execution in MoveIt.

| Joint variables J1–J5 (deg) | End-effector position: MoveIt configuration value | End-effector position: real value |
|-----------------------------|---------------------------------------------------|-----------------------------------|
| | | |
| | | |
| | | |

## Result

The inverse kinematics of the xArm5 Lite was determined using MoveIt. For each target end-effector position, the joint variables were obtained, and the end-effector position was verified using the TF listener.
