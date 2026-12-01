# Hybrid LiDAR + RGB-D Navigation and Mapping for Delivery Robots (ROS2)

Final-year research project, BSc (Hons) in Science and Technology (Mechatronics), Uva Wellassa University of Sri Lanka, 2025.

**Author:** Saththiyarupini Chandrakumar
**Supervisors:** Dr. A.R.P.C.C.J. Amarasinghe and Dr. R.M.T.C.B. Ekanayake

A ROS2 navigation stack for a simulated delivery robot. The robot fuses a 2D LiDAR and an RGB-D camera (Microsoft Kinect model). LiDAR is used for mapping and localisation. Both sensors feed the Nav2 costmaps for obstacle detection.

![Hybrid mapping and navigation system](images/11_hybrid_system_diagram.png)

## Key result

In repeated missions in Gazebo, the hybrid set-up reached the highest navigation success rate:

| Configuration | Mapping | Navigation success |
| --- | --- | --- |
| RGB-D only | Noisy, incomplete maps; frequent localisation loss | ~45% |
| LiDAR only | Accurate, stable maps; no semantic detail | ~85% |
| **Hybrid LiDAR + RGB-D** | LiDAR geometry plus RGB-D near-range obstacle detection | **~95%** |

![Navigation success rates](images/13_navigation_success_rates.png)

## How it works

| Part | Tool | Role |
| --- | --- | --- |
| Simulation | Gazebo | Robot model and delivery world |
| Visualisation | RViz2 | Scans, point clouds, maps, goals |
| Depth to scan | `depthimage_to_laserscan` | Converts RGB-D depth to a 2D scan on `/scan_rgbd` |
| Mapping | `slam_toolbox` (online async) | Builds the occupancy map from LiDAR `/scan` |
| Localisation | AMCL | LiDAR-based localisation on the saved map |
| Navigation | Nav2 (NavFn planner, DWB controller) | Costmaps use **both** `/scan` and `/scan_rgbd` |

![Workflow](images/12_workflow_diagram.png)

## Screenshots

| | |
| --- | --- |
| ![Robot model](images/01_robot_model_urdf.png) Robot model | ![Gazebo world](images/02_gazebo_delivery_world.jpg) Gazebo delivery world |
| ![LiDAR scan](images/03_rviz_lidar_scan.jpg) LiDAR scan `/scan` in RViz2 | ![RGB-D virtual scan](images/04_rviz_rgbd_virtual_scan.jpg) RGB-D virtual scan `/scan_rgbd` |
| ![RGB-D point cloud](images/05_rviz_rgbd_pointcloud.jpg) RGB-D point cloud | ![RGB-D-only mapping failure](images/06_rgbd_only_mapping_failure.jpg) RGB-D-only mapping fails |
| ![slam_toolbox](images/07_slam_toolbox_terminal.jpg) slam_toolbox running | ![Mapping in progress](images/08_mapping_in_progress.jpg) Mapping in progress |
| ![Final map](images/09_final_lidar_map.jpg) Final LiDAR occupancy map | ![Navigation](images/10_nav2_navigation.jpg) Navigation with Nav2 |

## Repository contents

```
config/
  nav2_params.yaml                  Nav2 settings; costmaps use /scan and /scan_rgbd
  mapper_params_online_async.yaml   slam_toolbox mapping settings
launch/
  depth_laserscan.launch.py         RGB-D depth image -> /scan_rgbd
images/                             Screenshots and figures from the dissertation
```

## Run order

Tested with Ubuntu 20.04 and ROS2 Foxy. The robot package is named `my_robot` inside the workspace `~/my_robot_ws`.

```bash
# 1. Build and source the workspace
cd ~/my_robot_ws
colcon build --symlink-install
source install/setup.bash

# 2. Start the robot in Gazebo
ros2 launch my_robot launch_sim.launch.py gui:=true

# 3. Open RViz2
rviz2 -d src/my_robot/config/main.rviz

# 4. Convert RGB-D depth to a laser scan
ros2 launch my_robot depth_laserscan.launch.py

# 5. Only if needed: static transform between camera frames
ros2 run tf2_ros static_transform_publisher 0 0 0 0 0 0 camera_link_optical camera_depth_frame

# 6. Mapping
ros2 launch slam_toolbox online_async_launch.py \
    params_file:=src/my_robot/config/mapper_params_online_async.yaml \
    use_sim_time:=true

# 7. Navigation (hybrid costmaps)
ros2 launch nav2_bringup navigation_launch.py \
    params_file:=$HOME/my_robot_ws/src/my_robot/config/nav2_params.yaml \
    use_sim_time:=true
```

Set a goal in RViz2 with **2D Goal Pose**.

## Limitations and next steps

- All results are from simulation. The next step is testing on a real robot to measure the simulation-to-reality gap.
- Fusion is loosely coupled (two scans in one costmap). Future work: tightly coupled, adaptive LiDAR-RGB-D-IMU fusion.
- The RGB colour stream is not yet used. Future work: semantic, people-aware costmap layers.

## Citation

Chandrakumar, S. (2025). *Smart Navigation and Precision Mapping with RGB-D Camera and LiDAR for Delivery* (BSc dissertation). Uva Wellassa University of Sri Lanka.
