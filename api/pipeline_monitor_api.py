"""
Real-Time Pipeline Monitor API
"""

import json
import asyncio
from fastapi import FastAPI, WebSocket


PROGRESS_FILE = "results/pipeline_progress.json"

app = FastAPI()


@app.websocket("/pipeline_status")

async def pipeline_status(websocket: WebSocket):

    await websocket.accept()

    while True:

        try:

            with open(PROGRESS_FILE) as f:
                data = json.load(f)

            await websocket.send_json(data)

        except:
            await websocket.send_json({"status": "waiting"})

        await asyncio.sleep(2)