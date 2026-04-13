import asyncio
from fastapi import FastAPI
from app.db_conf import engine, async_session  # Ensure engine and async_session are defined in db_conf
from sqlalchemy.orm import sessionmaker
from app.db.models import Base  # Ensure Base is defined in a models module
from app.router import Router  # Ensure Router is implemented correctly
import os
from icecream import ic
from dotenv import load_dotenv
load_dotenv()

app = FastAPI()

# Initialize the database
async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# Initialize the FastAPI app
app = FastAPI()

# Setup routes
router = Router(app,async_session)

# Run the DB initialization on startup
@app.on_event("startup")
async def on_startup():
    ic("Starting up the application...")
    await init_db()