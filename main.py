from fastapi import FastAPI
from . import models, database
from .routers import users

# Create DB tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

# Include routers
app.include_router(users.router)
