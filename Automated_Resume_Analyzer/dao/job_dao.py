from config import get_supabase
from models.models import Job
class JobDAO:
    @staticmethod
    def add_job(job: Job):
        data = {
            "job_title": job.job_title,
            "required_skills": job.required_skills
        }
        supabase = get_supabase()  # Call the function to get the client
        supabase.table("jobs").insert(data).execute()

    @staticmethod
    def get_all_jobs():
        supabase = get_supabase()  # Call the function here as well
        res = supabase.table("jobs").select("*").execute()
        return res.data if res.data else []
