"""
gazebo.launch.py  —  Gazebo Harmonic simülasyonu

Başlatır:
  - Gazebo Harmonic  (gz sim, boş dünya)
  - robot_state_publisher
  - ros_gz_sim create  (robotu dünyaya ekle)
  - ros_gz_bridge      (clock + joint_states köprüsü)

Kullanım:
  ros2 launch robot_description gazebo.launch.py
  ros2 launch robot_description gazebo.launch.py gz_world:=my_world.sdf
"""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess, TimerAction
from launch.substitutions import Command, LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    pkg_share = get_package_share_directory('robot_description')
    urdf_file = os.path.join(pkg_share, 'urdf', 'robot.urdf.xacro')

    # ── Argümanlar ──────────────────────────────────────────────────────────
    gz_world_arg = DeclareLaunchArgument(
        'gz_world',
        default_value='empty.sdf',
        description='Gazebo dünya dosyası',
    )

    gz_world = LaunchConfiguration('gz_world')

    # xacro → URDF  (ParameterValue string wrap — YAML parse hatasını önler)
    robot_description = {
        'robot_description': ParameterValue(
            Command(['xacro ', urdf_file]), value_type=str
        )
    }

    # ── robot_state_publisher ────────────────────────────────────────────────
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[robot_description],
    )

    # ── Gazebo Harmonic ──────────────────────────────────────────────────────
    gazebo = ExecuteProcess(
        cmd=['gz', 'sim', '-r', gz_world],
        output='screen',
    )

    # ── Robot spawn (Gazebo başladıktan 10 sn sonra) ─────────────────────────
    # -world empty: Gazebo'nun dünya adını doğrudan belirt
    spawn_robot = TimerAction(
        period=10.0,
        actions=[
            Node(
                package='ros_gz_sim',
                executable='create',
                arguments=[
                    '-world', 'empty',
                    '-name', 'robot_arm',
                    '-topic', '/robot_description',
                    '-x', '0.0',
                    '-y', '0.0',
                    '-z', '0.0',
                ],
                output='screen',
            )
        ],
    )

    # ── ROS-Gazebo köprüsü ───────────────────────────────────────────────────
    # Gazebo → ROS: saat senkronizasyonu
    # ROS    → Gz: joint komutları (ileride ros2_control eklenince)
    bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        name='ros_gz_bridge',
        arguments=[
            '/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock',
        ],
        output='screen',
    )

    return LaunchDescription([
        gz_world_arg,
        robot_state_publisher,
        gazebo,
        spawn_robot,
        bridge,
    ])
