import pandas as pd
import matplotlib.pyplot as plt
import os

def analyze_results(df):
    """
    Takes a DataFrame with columns: Name, Marks
    Returns summary dictionary
    """

    total_students = len(df)
    passed_students = df[df["Marks"] >= 35]
    failed_students = df[df["Marks"] < 35]

    pass_percentage = (len(passed_students) / total_students) * 100
    fail_percentage = (len(failed_students) / total_students) * 100

    topper = df.loc[df["Marks"].idxmax()]

    avg_marks = df["Marks"].mean()

    return {
        "total_students": total_students,
        "passed": len(passed_students),
        "failed": len(failed_students),
        "pass_percentage": round(pass_percentage, 2),
        "fail_percentage": round(fail_percentage, 2),
        "topper": {"name": topper["Name"], "marks": topper["Marks"]},
        "average_marks": round(avg_marks, 2)
    }

def generate_graphs(df, output_folder="static"):
    """
    Generates bar and pie charts for student results
    """

    # Bar chart of marks
    plt.figure(figsize=(8, 5))
    plt.bar(df["Name"], df["Marks"], color="skyblue")
    plt.xticks(rotation=45)
    plt.ylabel("Marks")
    plt.title("Student Marks")
    plt.tight_layout()
    bar_chart_path = os.path.join(output_folder, "marks_chart.png")
    plt.savefig(bar_chart_path)
    plt.close()

    # Pie chart pass/fail
    pass_count = len(df[df["Marks"] >= 35])
    fail_count = len(df[df["Marks"] < 35])
    plt.figure(figsize=(5, 5))
    plt.pie([pass_count, fail_count],
            labels=["Pass", "Fail"],
            autopct="%1.1f%%",
            colors=["green", "red"])
    plt.title("Pass/Fail Percentage")
    pie_chart_path = os.path.join(output_folder, "pass_fail_chart.png")
    plt.savefig(pie_chart_path)
    plt.close()

    return {"bar_chart": bar_chart_path, "pie_chart": pie_chart_path}
