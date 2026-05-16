from fastapi import FastAPI
from graph import graph
import json
from fastapi.responses import StreamingResponse
import time
import dataset_loader
app = FastAPI()

with open("sample_logs.json") as f:
    dataset = json.load(f)


@app.get("/")
def home():

    return {
        "message": "Incident AI Platform Running"
    }

@app.get("/stream")
def stream():
    def event_stream():
        messages = [
            "Analyzing logs...\n",
            "Correlating metrics...\n",
            "Finding root cause...\n",
            "Generating summary...\n"
        ]
        for message in messages:
            time.sleep(1)
            yield message

    return StreamingResponse(
        event_stream(),
        media_type="text/plain"
    )

@app.get("/incidents")
def incidents():

    return dataset

@app.post("/analyze")
def analyze():

    logs = dataset_loader.load_logs()

    result = graph.invoke({
        "logs": logs
    })

    return result

@app.post("/analyze/{incident_id}")
def analyze(incident_id: int):

    incident = next(
        item for item in dataset
        if item["id"] == incident_id
    )

    result = graph.invoke({
        "logs": incident["logs"]
    })

    return result

