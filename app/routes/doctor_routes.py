from fastapi import APIRouter

router = APIRouter(
    prefix="/doctor",
    tags=["Doctor"]
)

@router.get("/dashboard")
def doctor_dashboard():

    return {
        "message": "Doctor Dashboard"
    }