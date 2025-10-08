class Job:
    def __init__(self,job_id=None,job_title="",required_skills=None):
        self.job_id=job_id
        self.job_title=job_title
        self.required_skills=required_skills or []
class Application:
    def __init__(self,application_id=None,candidate_id=None,job_id=None,score=0):
        self.application_id=application_id
        self.candidate_id=candidate_id
        self.job_id=job_id
        self.score=score
class Candidate:
    def __init__(self,candidate_id=None,name="",email="",skills=None):
        self.candidate_id=candidate_id
        self.name=name
        self.email=email
        self.skills=skills or []


        



