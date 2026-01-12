from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import prompt, edit

app = FastAPI(title="NetWeb Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(prompt.router, prefix="/api")
app.include_router(edit.router, prefix="/api")
