from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.routers import auth, sweets, inventory

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Sweet Shop API",
    version="0.1.0",
    description="Sweet Shop Management System"
)

# ✅ ADD THIS EXACT BLOCK
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Sweet Shop API is running"}

# Routers
app.include_router(auth.router, prefix="/api/auth", tags=["Auth"])
app.include_router(sweets.router, prefix="/api/sweets", tags=["Sweets"])
app.include_router(inventory.router, prefix="/api/inventory", tags=["Inventory"])
