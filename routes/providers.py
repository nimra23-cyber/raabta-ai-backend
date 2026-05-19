from fastapi import APIRouter
from database.supabase_client import supabase

router = APIRouter()

@router.get("/providers")

def get_providers(service_type: str):

    response = supabase.table("providers") \
        .select("*") \
        .eq("service_type", service_type) \
        .execute()

    return response.data