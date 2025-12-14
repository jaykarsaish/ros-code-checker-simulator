def run_simulation():
    """
    Mock simulation runner for robotic arm
    """

    simulation_result = {
        "simulator": "Gazebo (mocked)",
        "robot": "6-DOF arm",
        "object": "cube",
        "target_reached": True,
        "joint_motion_recorded": True,
        "screenshots_captured": 3,
        "status": "SUCCESS"
    }

    return simulation_result
