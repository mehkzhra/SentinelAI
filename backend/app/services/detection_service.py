from ultralytics import YOLO
from PIL import Image
import os

model = YOLO("yolov8n.pt")


def detect_objects(image_path):

    results = model(image_path)

    detected = []

    for result in results:
        boxes = result.boxes

        for box in boxes:
            cls = int(box.cls[0])
            name = model.names[cls]
            conf = float(box.conf[0])

            detected.append({
                "object": name,
                "confidence": round(conf, 2)
            })

    return detected