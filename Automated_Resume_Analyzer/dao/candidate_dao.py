from config import get_supabase
from models.models import Candidate

class CandidateDAO:
    @staticmethod
    def add_candidate(candidate: Candidate):
        data = {
            "name": candidate.name,
            "email": candidate.email,
            "skills": candidate.skills
        }
        supabase = get_supabase()
        supabase.table("candidates").insert(data).execute()

    @staticmethod
    def get_all_candidates():
        supabase = get_supabase()
        res = supabase.table("candidates").select("*").execute()
        return res.data if res.data else []
    @staticmethod
    def get_candidate_by_email(email: str):
        supabase = get_supabase()
        res = supabase.table("candidates").select("*").eq("email", email).execute()
        if res.data:
            return res.data[0]  
        return None
