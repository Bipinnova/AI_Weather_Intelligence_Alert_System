import csv
import os
from datetime import datetime


def save_report(weather, analysis):

    os.makedirs("reports", exist_ok=True)

    file_exists = os.path.exists(
        "reports/weather_report.csv"
    )

    with open(
        "reports/weather_report.csv",
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "timestamp",
                "city",
                "temperature",
                "condition",
                "risk_level"
            ])

        writer.writerow([
            datetime.now(),
            weather["city"],
            weather["temperature"],
            weather["condition"],
            analysis["risk_level"]
        ])