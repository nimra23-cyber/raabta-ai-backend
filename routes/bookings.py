from fastapi import APIRouter
from database.supabase_client import supabase

router = APIRouter()

@router.post("/book")
def create_booking(data: dict):

    booking = {
        "provider_name": data["provider_name"],
        "customer_name": data["customer_name"],
        "service_type": data["service_type"],
        "booking_time": data["booking_time"],
        "status": "Confirmed"
    }

    response = supabase.table("bookings") \
        .insert(booking) \
        .execute()

    # Update provider availability
    supabase.table("providers") \
        .update({"available": False}) \
        .eq("name", "Ali AC Services") \
        .execute()

    # Notification insert
    notification = {
        "customer_name": data["customer_name"],
        "message": f"Your booking with {data['provider_name']} is confirmed.",
        "status": "sent"
    }

    supabase.table("notifications") \
        .insert(notification) \
        .execute()

    return {
        "message": "Booking Confirmed",
        "booking": response.data
    }


# NEW GET API ADD HERE
@router.get("/bookings")
def get_bookings():

    response = supabase.table("bookings") \
        .select("*") \
        .execute()

    return response.data