from fastapi import FastAPI

from routes.providers import router as provider_router
from routes.bookings import router as booking_router
from routes.notifications import router as notification_router

app = FastAPI()

app.include_router(provider_router)
app.include_router(booking_router)
app.include_router(notification_router)

@app.get("/")
def home():
    return {"message": "RaabtaAI Backend Running"}