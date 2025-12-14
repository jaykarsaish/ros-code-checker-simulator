import os
import subprocess

def check_python_syntax(file_path):
    """
    Uses flake8 to check Python syntax
    """
    result = subprocess.run(
        ["flake8", file_path],
        capture_output=True,
        text=True
    )
    return result.stdout.strip()

def detect_ros_elements(file_path):
    """
    Detects ROS-specific keywords
    """
    keywords = [
        "rospy.init_node",
        "create_publisher",
        "Publisher",
        "Subscriber",
        "create_subscription"
    ]
    found = []

    with open(file_path, "r", errors="ignore") as f:
        code = f.read()
        for k in keywords:
            if k in code:
                found.append(k)

    return found

def check_ros_structure(folder):
    package_xml_found = False
    build_file_found = False

    for root, _, files in os.walk(folder):
        if "package.xml" in files:
            package_xml_found = True
        if "CMakeLists.txt" in files or "setup.py" in files:
            build_file_found = True

    return {
        "package.xml_found": package_xml_found,
        "build_file_found": build_file_found
    }


def run_checker(folder):
    """
    Main checker function
    """
    report = {
        "structure": check_ros_structure(folder),
        "files": []
    }

    for root, _, files in os.walk(folder):
        for file in files:
            if file.endswith(".py"):
                path = os.path.join(root, file)

                report["files"].append({
                    "file_name": file,
                    "syntax_errors": check_python_syntax(path),
                    "ros_elements": detect_ros_elements(path)
                })

    return report
