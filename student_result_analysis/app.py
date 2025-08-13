from flask import Flask, render_template, request
import pandas as pd
import os
from analysis.student_analysis import analyze_results, generate_graphs

app = Flask(__name__)

# Folder paths
UPLOAD_FOLDER = "data/uploads"
CHART_FOLDER = "static/charts"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["CHART_FOLDER"] = CHART_FOLDER

# Ensure folders exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(CHART_FOLDER, exist_ok=True)

# ---------------- ROUTES ----------------

@app.route("/", methods=["GET"])
def index():
    """Home page with file upload form"""
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():
    """Handle file uploads and generate results"""
    if "file" not in request.files:
        return "No file part in the request."

    file = request.files["file"]

    if file.filename == "":
        return "No file selected."

    # Save uploaded file
    file_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(file_path)

    # Read CSV or Excel
    try:
        if file.filename.lower().endswith(".csv"):
            df = pd.read_csv(file_path)
        elif file.filename.lower().endswith(".xlsx"):
            df = pd.read_excel(file_path)
        else:
            return "Invalid file format. Please upload CSV or Excel."
    except Exception as e:
        return f"Error reading file: {e}"

    # Analyze data
    results = analyze_results(df)

    # Generate charts in static folder
    chart_files = generate_graphs(df)

    # Convert to relative paths for HTML (static is implied in URL)
    charts = {
        "bar_chart": f"charts/{chart_files['bar_chart']}",
        "pie_chart": f"charts/{chart_files['pie_chart']}"
    }

    return render_template("results.html", results=results, charts=charts)


if __name__ == "__main__":
    app.run(debug=True, port=5001)
