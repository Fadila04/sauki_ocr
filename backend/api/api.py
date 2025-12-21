from fastapi import FastAPI
from kyc_routes import router as kyc_router

app = FastAPI(title="KYC API")

app.include_router(kyc_router)
