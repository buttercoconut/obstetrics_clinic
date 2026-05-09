# main.py
from fastapi import FastAPI
from .app import routes

app = FastAPI(title='Obstetrics Clinic API')

app.include_router(routes.router)
