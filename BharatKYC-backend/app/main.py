from fastapi import FastAPI
from app.api import user_routes  # ⬅️ Import the users API router

app = FastAPI(title="BharatKYC Backend", version="1.0")

# Default route
@app.get("/")
def home():
    return {"message": "Welcome to BharatKYC Backend 🚀"}

# Register user routes
app.include_router(user_routes.router)
