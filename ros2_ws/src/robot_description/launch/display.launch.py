"""
display.launch.py  —  Robot görselleştirme (RViz2)

Başlatır:
  - robot_state_publisher   (xacro → URDF yayını)
  - joint_state_publisher_gui  (eklem slider'ları)
  - rviz2                   (3D görselleştirme)

Kullanım:
  ros2 launch robot_description display.launch.py
  ros2 launch robot_description display.launch.py use_gui:=false
  ros2 launch robot_description display.launch.py use_rviz:=false
"""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition, UnlessCondition
from launch.substitutions import Command, LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    pkg_share = get_package_share_directory('robot_description')

    urdf_file    = os.path.join(pkg_share, 'urdf',   'robot.urdf.xacro')
    rviz_config  = os.path.join(pkg_share, 'config', 'robot.rviz')

    # ── Argümanlar ──────────────────────────────────────────────────────────
    use_gui_arg = DeclareLaunchArgument(
        'use_gui',
        default_value='true',
        description='joint_state_publisher_gui kullan (true) veya statik yayın (false)',
    )
    use_rviz_arg = DeclareLaunchArgument(
        'use_rviz',
        default_value='true',
        description='RViz2 başlat',
    )

    use_gui  = LaunchConfiguration('use_gui')
    use_rviz = LaunchConfiguration('use_rviz')

    # xacro ile URDF üret — ParameterValue(str) XML'in YAML parse edilmesini önler
    robot_description = {
        'robot_description': ParameterValue(Command(['xacro ', urdf_file]), value_type=str)
    }

    # ── Node'lar ─────────────────────────────────────────────────────────────
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[robot_description],
    )

    # Slider GUI (interaktif)
    joint_state_publisher_gui = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        name='joint_state_publisher_gui',
        condition=IfCondition(use_gui),
    )

    # Sıfır-pozisyon yayıncı (GUI olmadan)
    joint_state_publisher = Node(
        package='joint_state_publisher',
        executable='joint_state_publisher',
        name='joint_state_publisher',
        condition=UnlessCondition(use_gui),
    )

    rviz = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d', rviz_config],
        output='screen',
        condition=IfCondition(use_rviz),
    )

    return LaunchDescription([
        use_gui_arg,
        use_rviz_arg,
        robot_state_publisher,
        joint_state_publisher_gui,
        joint_state_publisher,
        rviz,
    ])
