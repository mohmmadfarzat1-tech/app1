from fastapi import FastAPI, APIRouter
import os


base_router = APIRouter(
    prefix="/api/V1",
    tags=["/api_V1"]
)

@base_router.get("/")
async def welcome():
    app_name = os.getenv('APP_NAME')
    app_version = os.getenv('APP_VERSION')
    return {
        "app_name": app_name,
        "app_vesion":app_version,
    }