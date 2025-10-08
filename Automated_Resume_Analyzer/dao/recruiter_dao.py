from config import get_supabase

class RecruiterDAO:
    @staticmethod
    def add_recruiter(username, password):
        supabase = get_supabase()
        supabase.table("recruiters").insert({"username": username, "password": password}).execute()

    @staticmethod
    def get_recruiter(username, password):
        supabase = get_supabase()
        res = supabase.table("recruiters").select("*").eq("username", username).eq("password", password).execute()
        if res.data:
            return res.data[0]
        return None
