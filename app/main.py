import os
import uuid
from fastapi import FastAPI, UploadFile, File
from app.database import engine, SessionLocal
from app.models import Base
from app.schemas import ClaimCreate
from app.agents.intake_agent import validate_claim
from app.agents.classifier_agent import classify_claim
from app.repositories.claim_repository import (
    create_claim,
    get_claim_statistics
)
from app.services.ocr_service import extract_text

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Insurance AI System Running"}

@app.post("/claims")
def submit_claim(claim: ClaimCreate):

    valid = validate_claim(claim)

    if not valid:
        return {
            "error": "Invalid claim description"
        }

    claim_type = classify_claim(
        claim.description
    )

    db = SessionLocal()

    new_claim = create_claim(
        db=db,
        customer_name=claim.customer_name,
        description=claim.description,
        claim_type=claim_type
    )

    return {
        "id": new_claim.id,
        "customer_name": new_claim.customer_name,
        "claim_type": new_claim.claim_type,
        "status": new_claim.status
    }
    
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    file_id = str(uuid.uuid4())
    file_path = f"{UPLOAD_DIR}/{file_id}_{file.filename}"

    contents = await file.read()

    with open(file_path, "wb") as f:
        f.write(contents)
    text = None

    if file.filename.endswith((".png", ".jpg", ".jpeg")):
        text = extract_text(file_path)
    return {
        "file_id": file_id,
        "filename": file.filename,
        "path": file_path,
        "extracted_text": text
    }

@app.get("/statistics")
def statistics():

    db = SessionLocal()

    stats = get_claim_statistics(db)

    return {
        "statistics": [
            {
                "claim_type": row[0],
                "total": row[1]
            }
            for row in stats
        ]
    }