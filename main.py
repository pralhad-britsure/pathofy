import uvicorn
from fastapi import FastAPI
from src.model.user import User
from src.database import engine
from fastapi.middleware.cors import CORSMiddleware
from src.api import auth as auth_router
from src.model.user import Base
from src.api.pathologist import router as pathologist_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="PathoFy API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router.router, prefix="/auth")
app.include_router(pathologist_router, prefix="/api")


@app.get("/")
def read_root():
    return {"message": "Welcome to PathoFy API"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
