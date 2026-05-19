from fastapi import APIRouter
from database.supabase_client import supabase

router = APIRouter()

@router.post("/send-notification")
def send_notification(data: dict):

    notification = {
        "customer_name": data["customer_name"],
        "message": data["message"],
        "status": "sent"
    }

    response = supabase.table("notifications") \
        .insert(notification) \
        .execute()

    return {
        "message": "Notification Sent",
        "notification": response.data
    }


# NEW GET API ADD HERE
@router.get("/notifications")
def get_notifications():

    response = supabase.table("notifications") \
        .select("*") \
        .execute()

    return response.data