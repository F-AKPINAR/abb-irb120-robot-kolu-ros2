#!/usr/bin/env python3
"""
ABB IRB 120 Gazebo Launch File
Robot'u Gazebo'da başlatır ve RViz2 ile görüntülenmeyi sağlar
"""

import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node

def generate_launch_description():
    pkg_share = get_package_share_directory('abb_irb120_moveit')
    urdf_file = os.path.join(pkg_share, '..', '..', 'urdf', 'abb_irb120.urdf')

    # URDF dosyasını oku
    with open(urdf_file, 'r') as f:
        robot_description = f.read()

    return LaunchDescription([
        # 1. Gazebo Server (Fizik simülasyonu)
        ExecuteProcess(
            cmd=['gazebo', '--verbose', '-s', 'libgazebo_ros_init.so', '-s', 'libgazebo_ros_factory.so'],
            output='screen'
        ),

        # 2. Robot'u Gazebo'ya yerleştir
        Node(
            package='gazebo_ros',
            executable='spawn_entity.py',
            arguments=['-entity', 'abb_irb120', '-topic', 'robot_description'],
            output='screen'
        ),

        # 3. Robot State Publisher (Robot'un durumunu yayınla)
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            output='screen',
            parameters=[{'robot_description': robot_description}]
        ),

        # 4. RViz2 Visualization
        Node(
            package='rviz2',
            executable='rviz2',
            output='screen'
        ),

        # 5. Joint State Publisher GUI (Joint'leri manuel kontrol et)
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
            output='screen'
        )
    ])
