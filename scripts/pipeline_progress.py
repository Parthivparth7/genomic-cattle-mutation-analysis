"""
Pipeline Progress Logger
Writes pipeline status updates to a JSON file
for real-time monitoring.
"""

import json
import os
from datetime import datetime


PROGRESS_FILE = "results/pipeline_progress.json"


def update_progress(step, status):

    os.makedirs("results", exist_ok=True)

    data = {
        "step": step,
        "status": status,
        "timestamp": str(datetime.now())
    }

    with open(PROGRESS_FILE, "w") as f:
        json.dump(data, f)


if __name__ == "__main__":
    update_progress("pipeline", "started")