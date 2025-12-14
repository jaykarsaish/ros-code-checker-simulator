import sys
import os
import zipfile
import shutil

# Add project root to Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, render_template, request

from backend.checker import run_checker
from backend.report_generator import generate_reports
from simulator.run_simulation import run_simulation

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    checker_report = None
    simulation_report = None
    report_files = None

    if request.method == "POST":

        # STEP 2: CLEAN uploads/ BEFORE NEW UPLOAD
        for item in os.listdir(UPLOAD_FOLDER):
            item_path = os.path.join(UPLOAD_FOLDER, item)
            if os.path.isdir(item_path):
                shutil.rmtree(item_path)
            else:
                os.remove(item_path)

        uploaded_file = request.files["file"]

        if uploaded_file:
            file_path = os.path.join(UPLOAD_FOLDER, uploaded_file.filename)
            uploaded_file.save(file_path)

            # Extract ZIP if uploaded
            if uploaded_file.filename.endswith(".zip"):
                with zipfile.ZipFile(file_path, 'r') as zip_ref:
                    zip_ref.extractall(UPLOAD_FOLDER)

            # Run checker
            checker_report = run_checker(UPLOAD_FOLDER)

            # Generate reports
            report_files = generate_reports(checker_report)

            # Run simulation (mocked)
            simulation_report = run_simulation()

    return render_template(
        "index.html",
        checker_report=checker_report,
        simulation_report=simulation_report,
        report_files=report_files
    )

if __name__ == "__main__":
    app.run(debug=True)
