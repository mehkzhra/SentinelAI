from app.routes.auth_route import router as auth_router
from fastapi import FastAPI
from app.database.db import engine, Base
from app.routes.detection_route import router as detection_router
from fastapi.middleware.cors import CORSMiddleware


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SentinelAI API",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(auth_router)
app.include_router(detection_router)


@app.get("/")

def root():
    return {"message": "SentinelAI Backend Running"}