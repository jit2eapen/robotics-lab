# Experiment 3: Localization of a Mobile Robot using LIDAR

*Lab record: Exercise No. 7*

## Aim

Understand how a mobile robot can perform localization. Perform SLAM (Simultaneous Localization And Mapping), save the map and navigate through the map.

## Theory

**Localization** is the process by which a robot determines its position and orientation within an environment. In mobile robotics this is often done using **SLAM (Simultaneous Localization and Mapping)**: the robot builds a map of an unknown environment while estimating its own pose within that map at the same time. On platforms like the TurtleBot, SLAM enables autonomous navigation by continuously updating the robot's position from sensor data and the map built so far. This is essential where no prior map is available or reliable.

A key sensor for SLAM is **LIDAR (Light Detection and Ranging)**. LIDAR emits laser pulses and measures the time taken for the reflections to return from surrounding objects. From this it calculates distances accurately and builds detailed information about obstacles and surfaces. Its high precision and wide field of view make it well suited for mapping and obstacle detection.

In SLAM, LIDAR data is used to detect features of the environment, which are matched over time to estimate the robot's movement. As the robot moves, it keeps refining both the map and its own location in it. This lets the robot navigate efficiently, avoid obstacles and operate autonomously.

In this experiment, SLAM is done with **Cartographer**, and navigation with **Navigation2 (Nav2)**. Nav2 uses **AMCL (Adaptive Monte Carlo Localization)** to estimate the robot's pose on the saved map by matching the LIDAR scan with the map.

## Procedure

Software: ROS 2 Jazzy, Gazebo Harmonic, RViz2, TurtleBot3 (burger).

1. Install Gazebo Harmonic and the required dependencies:

   ```bash
   sudo apt-get update
   sudo apt-get install curl lsb-release gnupg

   sudo curl https://packages.osrfoundation.org/gazebo.gpg \
     --output /usr/share/keyrings/pkgs-osrf-archive-keyring.gpg

   echo "deb [arch=$(dpkg --print-architecture) \
   signed-by=/usr/share/keyrings/pkgs-osrf-archive-keyring.gpg] \
   http://packages.osrfoundation.org/gazebo/ubuntu-stable \
   $(lsb_release -cs) main" | sudo tee /etc/apt/sources.list.d/gazebo-stable.list > /dev/null

   sudo apt-get update
   sudo apt-get install gz-harmonic
   ```

2. Install the Cartographer packages for SLAM and the Navigation2 packages for autonomous navigation:

   ```bash
   sudo apt update
   sudo apt install ros-jazzy-cartographer ros-jazzy-cartographer-ros
   sudo apt install ros-jazzy-navigation2 ros-jazzy-nav2-bringup
   ```

3. Source the ROS 2 Jazzy environment:

   ```bash
   source /opt/ros/jazzy/setup.bash
   ```

4. Create a workspace and clone the TurtleBot3 simulation packages:

   ```bash
   mkdir -p ~/turtlebot3_ws/src
   cd ~/turtlebot3_ws/src/
   git clone -b jazzy https://github.com/ROBOTIS-GIT/turtlebot3_simulations.git
   ```

5. Build the workspace:

   ```bash
   cd ~/turtlebot3_ws
   colcon build
   ```

6. Source the workspace setup file. **Do this, and set the robot model, in every new terminal:**

   ```bash
   source /opt/ros/jazzy/setup.bash
   source ~/turtlebot3_ws/install/setup.bash
   export TURTLEBOT3_MODEL=burger
   ```

   > On laptops with hybrid graphics, add `export DRI_PRIME=1` at the end of `~/.bashrc` (`gedit ~/.bashrc`, then `source ~/.bashrc`) so Gazebo uses the dedicated GPU.

7. Launch TurtleBot3 in the Gazebo simulation environment:

   ```bash
   ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
   ```

8. Open a new terminal and run keyboard teleoperation to control the robot manually:

   ```bash
   ros2 run turtlebot3_teleop teleop_keyboard
   ```

9. In a new terminal, launch SLAM using Cartographer to start creating the map:

   ```bash
   ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True
   ```

10. Teleoperate the robot to explore the whole environment, and let SLAM generate the map in RViz2.
11. Save the generated map (creates `~/map.yaml` and `~/map.pgm`):

    ```bash
    ros2 run nav2_map_server map_saver_cli -f ~/map
    ```

12. Stop Cartographer and teleop with **Ctrl + C**. Keep Gazebo running (or relaunch it as in step 7), and launch Navigation2 with the saved map:

    ```bash
    ros2 launch turtlebot3_navigation2 navigation2.launch.py use_sim_time:=True map:=$HOME/map.yaml
    ```

13. In RViz2, set the robot's initial pose with **2D Pose Estimate**. Click on the map where the robot actually is, and drag the large green arrow in the direction the robot is facing.
14. Verify localization: the laser scan data should line up with the map. If needed, repeat step 13, or drive the robot back and forth a little with teleop so AMCL narrows down its pose (small green arrows). Then stop teleop, so it doesn't send commands at the same time as Nav2.
15. Send navigation goals with **Nav2 Goal** in RViz2 to test autonomous path planning and obstacle avoidance.

## Observation

Attach screenshots of the observed ROS environment (Gazebo) and the generated map (RViz2).

| Trial | Goal position on map | Goal reached (Yes/No) | Remarks |
|-------|----------------------|-----------------------|---------|
| 1 | | | |
| 2 | | | |

## Result

Localization of a TurtleBot3 was performed using LIDAR. SLAM was used to build and save a map of the environment, and the robot was localized on the map and navigated to goal positions.
