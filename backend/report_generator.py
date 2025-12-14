import json
import os
from datetime import datetime

def generate_reports(report_data, report_name="checker_report"):
    """
    Generates both JSON and text reports
    """

    # Ensure reports directory exists
    os.makedirs("reports", exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    json_path = f"reports/{report_name}_{timestamp}.json"
    txt_path = f"reports/{report_name}_{timestamp}.txt"

    # JSON report
    with open(json_path, "w") as json_file:
        json.dump(report_data, json_file, indent=4)

    # Text report
    with open(txt_path, "w") as txt_file:
        txt_file.write("ROS CODE CHECKER REPORT\n")
        txt_file.write("=" * 30 + "\n\n")

        for key, value in report_data.items():
            txt_file.write(f"{key}:\n")
            txt_file.write(f"{value}\n\n")

    return json_path, txt_path
