from fastapi import FastAPI, Depends, HTTPException, status, Path, Query, Request
import time 

from sqlalchemy import text, select
from typing import List

from src.database.connect import get_db, engine, Base
from database.models import Owner, Cat
from src.routes.owners import owners

# Создаем таблицы в БД (если их нет)
Base.metadata.create_all(bind=engine)


app = FastAPI()


@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response




@app.get("/")
def root():
    return {}


app.include_router(owners.router, prefix="/api")
