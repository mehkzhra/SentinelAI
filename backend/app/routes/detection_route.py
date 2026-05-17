from app.auth.dependencies import get_current_user
from app.models.user_model import User
from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
from app.database.db import get_db
from app.models.detection_model import Detection
from app.services.detection_service import detect_objects
import shutil
import os

router = APIRouter()

UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/detect-threat")
async def detect_threat(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):

    file_path = f"{UPLOAD_DIR}/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    detected_objects = detect_objects(file_path)

    vehicle_count = sum(
        1 for obj in detected_objects
        if obj["object"] in ["car", "truck", "bus"]
    )

    if vehicle_count > 20:
        threat_level = "High"
    elif vehicle_count > 10:
        threat_level = "Medium"
    else:
        threat_level = "Low"

    detection = Detection(
        image_path=file_path,
        threat_level=threat_level,
        detected_objects=str(detected_objects)
    )

    db.add(detection)
    db.commit()
    db.refresh(detection)

    return {
        "message": "Threat detected successfully",
        "threat_level": threat_level,
        "detected_objects": detected_objects
    }