from fastapi import FastAPI, Depends, HTTPException, status, Request
import time 
from sqlalchemy import text

from src.database.connect import get_db
from src.database.models import Owner, Cat
from src.routes import owners, cats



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
app.include_router(cats.router, prefix='/api')
