from fastapi import FastAPI
from routes import sales_routes

app = FastAPI(title="Sales Analytics API")

app.include_router(sales_routes.router)

@app.get("/")
def home():
    return {"message": "API is running successfully 🚀"}