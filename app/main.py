from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.database import (
    engine,
    Base
)

from app.models.user_model import User

from app.routes.auth_routes import (
    router as auth_router
)

from app.routes.patient_routes import (
    router as patient_router
)

from app.routes.doctor_routes import (
    router as doctor_router
)

from app.routes.ai_routes import (
    router as ai_router
)

Base.metadata.create_all(
    bind=engine
)

app = FastAPI(
    title="DoctorBot API"
)

# CORS

app.add_middleware(
    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)

# ROUTES

app.include_router(auth_router)

app.include_router(patient_router)

app.include_router(doctor_router)

app.include_router(ai_router)

# TEST ROUTE

@app.get("/")
def home():

    return {
        "message":
        "DoctorBot Backend Running"
    }