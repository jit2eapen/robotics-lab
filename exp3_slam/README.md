# Experiment 3: Localization and SLAM of a Mobile Robot using LIDAR

## Objective

Understand how a mobile robot performs localization. Perform SLAM (Simultaneous Localization And Mapping) using the LIDAR on a TurtleBot3, save the map, and navigate through the map.

## Theory

### Localization

Localization is the process of a robot finding its own position and orientation in its environment.

### SLAM

In **SLAM**, the robot builds a map of an unknown environment and finds its position in that map at the same time. In this experiment SLAM is done with **Cartographer**, using the LIDAR on the TurtleBot3.

### LIDAR

**LIDAR (Light Detection and Ranging)** is a remote sensing method that uses pulsed laser light to measure the distance to obstacles. The TurtleBot3 has a 360° **LDS (Laser Distance Sensor)**, which gives the distance to the surroundings all around the robot.

### Navigation

After the map is saved, **Navigation2 (Nav2)** uses it to plan a path to a goal and avoid obstacles. **AMCL (Adaptive Monte Carlo Localization)** estimates the robot's pose on the map by matching the LIDAR scan with the map.

## Procedure

Use ROS 2 Jazzy, Gazebo Harmonic and RViz2 for this experiment.

### A. Installation (one time)

**Gazebo Harmonic**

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

**Cartographer and Navigation2**

```bash
sudo apt update
sudo apt install ros-jazzy-cartographer ros-jazzy-cartographer-ros
sudo apt install ros-jazzy-navigation2 ros-jazzy-nav2-bringup
```

**TurtleBot3 simulations**

```bash
source /opt/ros/jazzy/setup.bash

mkdir -p ~/turtlebot3_ws/src
cd ~/turtlebot3_ws/src/
git clone -b jazzy https://github.com/ROBOTIS-GIT/turtlebot3_simulations.git

cd ~/turtlebot3_ws
colcon build
```

**Enable the dedicated GPU (for laptops with hybrid graphics)**

Open `~/.bashrc` (`gedit ~/.bashrc`), add the line below at the end, then run `source ~/.bashrc`:

```bash
export DRI_PRIME=1
```

`DRI_PRIME=1` makes Gazebo use the dedicated GPU instead of the integrated GPU.

> In **every new terminal** below, first run:
> ```bash
> source /opt/ros/jazzy/setup.bash
> source ~/turtlebot3_ws/install/setup.bash
> export TURTLEBOT3_MODEL=burger
> ```

### B. SLAM (mapping)

1. **Terminal 1:** launch TurtleBot3 in the Gazebo world.

   ```bash
   ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
   ```

2. **Terminal 2:** launch Cartographer SLAM.

   ```bash
   ros2 launch turtlebot3_cartographer cartographer.launch.py use_sim_time:=True
   ```

3. **Terminal 3:** launch keyboard teleop.

   ```bash
   ros2 run turtlebot3_teleop teleop_keyboard
   ```

4. Drive the robot around the whole world with the keyboard until the map in RViz is complete.
5. **Terminal 4:** save the map.

   ```bash
   ros2 run nav2_map_server map_saver_cli -f ~/map
   ```

   This creates `~/map.yaml` and `~/map.pgm`.

### C. Navigation

1. Stop all programs from Part B with **Ctrl + C**.
2. **Terminal 1:** launch TurtleBot3 in Gazebo.

   ```bash
   ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
   ```

3. **Terminal 2:** launch Navigation2 with the saved map.

   ```bash
   ros2 launch turtlebot3_navigation2 navigation2.launch.py use_sim_time:=True map:=$HOME/map.yaml
   ```

4. **Estimate the initial pose.** This must be done before navigating.
   1. Click **2D Pose Estimate** in the RViz2 toolbar.
   2. Click on the map where the robot actually is, and drag the large green arrow in the direction the robot is facing.
   3. Repeat until the LDS scan data neatly overlaps the map.
5. **Refine the pose:** in Terminal 3, run `ros2 run turtlebot3_teleop teleop_keyboard`. Move the robot back and forth a little so AMCL narrows down its position (shown as small green arrows). Then stop teleop with **Ctrl + C**, so it doesn't send commands at the same time as Nav2.
6. **Navigate:** click **Nav2 Goal** (or **2D Goal Pose**) in RViz2 and click a goal on the map. The robot plans a path and moves to the goal.

## Observation

1. Screenshot of the map created by SLAM.
2. Screenshot of the robot navigating to a goal in RViz2.

| Trial | Goal position on map | Goal reached (Yes/No) | Remarks |
|-------|----------------------|-----------------------|---------|
| 1 | | | |
| 2 | | | |

## Result

SLAM was performed on a TurtleBot3 using LIDAR. The map was saved, and the robot was localized on the map and navigated to goal positions.
