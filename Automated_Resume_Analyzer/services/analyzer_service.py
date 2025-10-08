from dao.application_dao import ApplicationDAO
from dao.candidate_dao import CandidateDAO
from models.models import Job, Candidate, Application

class AnalyzerService:
    @staticmethod
    def calculate_score(candidate_skills, required_skills):
        # Convert all skills to lowercase for case-insensitive matching
        candidate_skills_lower = [s.lower() for s in candidate_skills]
        required_skills_lower = [s.lower() for s in required_skills]

        matched = len(set(candidate_skills_lower) & set(required_skills_lower))
        total = len(required_skills_lower)
        return round((matched / total) * 100, 2) if total > 0 else 0


    @staticmethod
    def rank_candidates_for_job(job: Job):
        candidates_data = CandidateDAO.get_all_candidates()
        ranked = []

        for data in candidates_data:
            candidate = Candidate(
                candidate_id=data.get("id"),
                name=data.get("name"),
                email=data.get("email"),
                skills=data.get("skills", [])
            )
            score = AnalyzerService.calculate_score(candidate.skills, job.required_skills)


            application = Application(
                candidate_id=candidate.candidate_id,
                job_id=job.job_id,
                score=score
            )
            ApplicationDAO.add_application(application)

            ranked.append((candidate, score))

        return sorted(ranked, key=lambda x: x[1], reverse=True)
