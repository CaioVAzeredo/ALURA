from fastapi import FastAPI

app = FastAPI()

from auth_routes import auth_routes
from order_routers import order_routers

#uvicorn main:app --reload