from fastapi import FastAPI
import models
from database import engine
from controller.todos_controller import router as todos_router

# Create py-venv command: python -m venv venv_name
# Activate venv command: venv_name\Scripts\activate.bat (command prompt (not powershell))
# Deactivate venv command: deactivate

# pip install fastapi
# pip install "uvicorn[standard]"

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

@app.get("/")
async def server_check():
    return {
        "message": "SSM API is running..",
    }

app.include_router(todos_router)