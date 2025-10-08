from config import get_supabase
from models.models import Application


class ApplicationDAO:
    @staticmethod
    def add_application(application: Application):
        data = {
            "candidate_id": application.candidate_id,
            "job_id": application.job_id,
            "score": application.score
        }
        supabase = get_supabase()
        supabase.table("applications").insert(data).execute()

    @staticmethod
    def get_all_applications():
        supabase = get_supabase()
        res = supabase.table("applications").select("*").execute()
        return res.data if res.data else []
