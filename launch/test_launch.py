#!/usr/bin/env python3
# test_launch.py
"""Launch file for demonstrating and testing the simple_raceline.

Source:
https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Launch/Launch-system.html
https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Launch/Using-Substitutions.html
"""

from launch import (
    LaunchDescription,
)

from launch.substitutions import (
    PathJoinSubstitution,
)

from launch_ros.actions import (
    Node,
)

from launch_ros.substitutions import (
    FindPackageShare,
)


def generate_launch_description() -> LaunchDescription:
    """Entry point function called by ros2 launch."""
    nodes = []


    # Map server
    nodes.append(
        Node(
            package = "nav2_map_server",
            executable = "map_server",
            name = "map_server",
            parameters = [
                {
                    "yaml_filename": PathJoinSubstitution([
                        FindPackageShare("simple_raceline"),
                        "maps",
                        "bunch_of_sticks.yaml",
                    ])
                },
            ],
        )
    )

    # Lifecycle manager (to turn on the map_server)
    nodes.append(
        Node(
            package = "nav2_lifecycle_manager",
            executable = "lifecycle_manager",
            name = "lifecycle_manager",
            parameters = [
                {
                    "node_names": [
                        "map_server",
                    ],
                    "autostart": True,
                },
            ],
        )
    )

    # Simple raceline node
    nodes.append(
        Node(
            package = "simple_raceline",
            executable = "simple_raceline",
            name = "simple_raceline",
            parameters = [],
        )
    )


    return LaunchDescription(nodes)
