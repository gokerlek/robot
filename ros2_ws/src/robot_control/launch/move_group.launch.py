"""
move_group.launch.py  —  MoveIt2 move_group sunucusu

Başlatır:
  - robot_state_publisher   (URDF yayını)
  - move_group              (MoveIt2 hareket planlama sunucusu)
  - rviz2                   (MoveIt2 MotionPlanning plugin ile)

Kullanım:
  ros2 launch robot_control move_group.launch.py
  ros2 launch robot_control move_group.launch.py use_rviz:=false
"""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import Command, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    robot_description_pkg  = get_package_share_directory('robot_description')
    robot_control_pkg      = get_package_share_directory('robot_control')

    # ── Dosya yolları ────────────────────────────────────────────────────────
    urdf_file   = os.path.join(robot_description_pkg, 'urdf', 'robot.urdf.xacro')
    srdf_file   = os.path.join(robot_control_pkg, 'srdf', 'robot_arm.srdf')

    kinematics_yaml         = os.path.join(robot_control_pkg, 'config', 'kinematics.yaml')
    joint_limits_yaml       = os.path.join(robot_control_pkg, 'config', 'joint_limits.yaml')
    moveit_controllers_yaml = os.path.join(robot_control_pkg, 'config', 'moveit_controllers.yaml')

    # ── Argümanlar ──────────────────────────────────────────────────────────
    use_rviz_arg = DeclareLaunchArgument(
        'use_rviz', default_value='true', description='RViz2 ile MoveIt2 görselleştirmesi')
    use_rviz = LaunchConfiguration('use_rviz')

    # ── Parametreler ─────────────────────────────────────────────────────────
    robot_description_content = Command(['xacro ', urdf_file])

    with open(srdf_file, 'r') as f:
        robot_description_semantic_content = f.read()

    import yaml
    with open(kinematics_yaml, 'r') as f:
        kinematics_config = yaml.safe_load(f)
    with open(joint_limits_yaml, 'r') as f:
        joint_limits_config = yaml.safe_load(f)
    with open(moveit_controllers_yaml, 'r') as f:
        moveit_controllers_config = yaml.safe_load(f)

    robot_description          = {'robot_description': robot_description_content}
    robot_description_semantic = {'robot_description_semantic': robot_description_semantic_content}

    # ── robot_state_publisher ────────────────────────────────────────────────
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[robot_description],
    )

    # ── MoveIt2 move_group ───────────────────────────────────────────────────
    move_group = Node(
        package='moveit_ros_move_group',
        executable='move_group',
        name='move_group',
        output='screen',
        parameters=[
            robot_description,
            robot_description_semantic,
            kinematics_config,
            joint_limits_config,
            moveit_controllers_config,
            {
                'use_sim_time': False,
                'publish_robot_description_semantic': True,
            },
        ],
    )

    # ── RViz2 MoveIt2 plugin ile ─────────────────────────────────────────────
    rviz_config = os.path.join(robot_control_pkg, 'config', 'moveit.rviz')

    rviz = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d', rviz_config] if os.path.exists(rviz_config) else [],
        parameters=[
            robot_description,
            robot_description_semantic,
            kinematics_config,
        ],
        output='screen',
        condition=IfCondition(use_rviz),
    )

    return LaunchDescription([
        use_rviz_arg,
        robot_state_publisher,
        move_group,
        rviz,
    ])
