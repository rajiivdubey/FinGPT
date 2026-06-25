from fastapi import FastAPI
from app.auth.router import router as auth_router
from app.database.db import Base, engine
from app.upload.router import router as upload_router
from app.transactions.router import router as transaction_router
app = FastAPI(title="FinGPT")
app.include_router(auth_router)

Base.metadata.create_all(bind=engine)
app.include_router(upload_router)

app.include_router(transaction_router)
@app.get("/")
async def home():
    return {"status": "FineGPT is working"}

