# ROS Code Checker & Simulation Preview Tool

## Overview
This project is a lightweight validation and simulation preview tool for ROS/ROS2 robotic arm code.  
It checks ROS package structure, validates node syntax, applies basic safety heuristics, generates reports, and runs a mocked simulation preview through a web interface.

The tool is designed to catch common issues **before deploying code to real hardware**.

---

## Features
- Upload ROS package (ZIP) or single ROS node
- Structural validation (`package.xml`, build files)
- Syntax checking of Python ROS nodes
- ROS keyword detection (`rospy.init_node`)
- Basic safety heuristics
- Automatic report generation (JSON + TXT)
- Simulation preview (Gazebo mocked)
- Simple web-based UI using Flask

---

## Project Structure

ros_code_checker/
│
├── backend/
│   ├── checker.py
│   ├── safety_checks.py
│   └── report_generator.py
│
├── simulator/
│   └── run_simulation.py
│
├── web/
│   ├── app.py
│   └── templates/
│       └── index.html
│
├── uploads/
├── reports/
├── test_packages/
│   ├── good_package/
│   └── bad_package/
│
├── requirements.txt
└── README.md


---

## How to Run

### 1. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate
````

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the application

```bash
python web/app.py
```

Open browser:

```
http://127.0.0.1:5000
```

---

## Usage

1. Upload a ROS package ZIP or a single Python ROS node
2. Click **Upload & Run**
3. View:

   * Checker report
   * Simulation result
   * Generated JSON and TXT reports

---

## Test Packages

* **good_package**
  Valid ROS package with `package.xml` and safe ROS node

* **bad_package**
  Missing structure and unsafe code

These are provided under `test_packages/`.

---

## Simulation Note

Gazebo simulation is **mocked** for demonstration purposes.
The architecture supports full Gazebo/CoppeliaSim integration in future iterations.

---

## Limitations

* ZIP extraction assumes standard ROS package layout
* Simulation is not physics-based
* Safety heuristics are rule-based and basic

---

## Future Improvements

* Full Gazebo or CoppeliaSim integration
* ROS2 support
* Advanced motion safety analysis
* Live simulation visualization
* Multi-package workspace validation

---

## Conclusion

This tool provides a fast and safe pre-deployment validation layer for robotic arm ROS code, helping developers detect issues early and improve reliability.

## Testing Notes
- Valid ROS package correctly detected (`package.xml_found: true`)
- Faulty package correctly failed structure checks
- Reports generated in JSON and TXT formats
- Simulation preview returned SUCCESS for valid input
