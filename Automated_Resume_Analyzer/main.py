from models.models import Job, Candidate
from dao.job_dao import JobDAO
from dao.candidate_dao import CandidateDAO
from services.analyzer_service import AnalyzerService


def recruiter_menu():
    while True:
        print("Recruiter Menu")
        print("1. Add Job")
        print("2. View Top Candidates")
        print("3. Exit")
        choice = input("Enter choice")

        if choice == "1":
            title = input("Job Title ")
            skills = input("Required Skills").split(",")
            job = Job(job_title=title.strip(),
                      required_skills=[s.strip() for s in skills])
            JobDAO.add_job(job)
            print("Job added successfully")

        elif choice == "2":
            jobs_data = JobDAO.get_all_jobs()
            if not jobs_data:
                print("No jobs available")
                continue

            for i, j in enumerate(jobs_data, 1):
                print(f"{i}. {j['job_title']}")

            j_choice = int(input("Select job number")) - 1
            selected_job_data = jobs_data[j_choice]

            selected_job = Job(
                job_id=selected_job_data.get("id"),
                job_title=selected_job_data.get("job_title"),
                required_skills=selected_job_data.get("required_skills", [])
            )

            ranked_candidates = AnalyzerService.rank_candidates_for_job(selected_job)

            print("Top Candidates")
            for candidate, score in ranked_candidates:
                print(f"{candidate.name} ({candidate.email}) - Score: {score}%")

        elif choice == "3":
            break

        else:
            print("Invalid choice")
def candidate_menu():
    while True:
        print("Candidate Menu")
        print("1 Register & Add Skills")
        print("2- Check compatibility score for a jon")
        print("3 Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            # Register candidate
            name = input("Name: ")
            email = input("Email: ")
            skills = input("Skills").split(",")

            candidate = Candidate(
                name=name.strip(),
                email=email.strip(),
                skills=[s.strip() for s in skills]
            )

            CandidateDAO.add_candidate(candidate)
            print("Candidate registered successfully")

        elif choice == "2":
            # Check compatibility
            email = input("Enter your registered email").strip()
            candidate_data = CandidateDAO.get_candidate_by_email(email)
            if not candidate_data:
                print("Candidate not found")
                continue

            candidate = Candidate(
                name=candidate_data["name"],
                email=candidate_data["email"],
                skills=candidate_data.get("skills", [])
            )

            # Fetch all jobs
            jobs_data = JobDAO.get_all_jobs()
            if not jobs_data:
                print("No jobs available")
                continue

            # List jobs
            for i, j in enumerate(jobs_data, 1):
                print(f"{i}. {j.get('job_title', 'No Title')}")

            j_choice = int(input("Enter job number to check compatibility ")) - 1
            if j_choice < 0 or j_choice >= len(jobs_data):
                print("Invalid choice")
                continue

            selected_job_data = jobs_data[j_choice]
            selected_job = Job(
                job_id=selected_job_data.get("job_id"),
                job_title=selected_job_data.get("job_title"),
                required_skills=selected_job_data.get("required_skills", [])
            )

    
            score = AnalyzerService.calculate_score(candidate.skills, selected_job.required_skills)
            print(f"Your compatibility score for '{selected_job.job_title}' is  {score}%\n")

        elif choice == "3":
            break

        else:
            print("Invalid choice")



def main():
    print("Automated Resume Analyzer")
    while True:
        print("1- Recruiter")
        print("2- Candidate")
        print("3 Exit")
        choice = input("Enter choice ")

        if choice == "1":
            recruiter_menu()
        elif choice == "2":
            candidate_menu()
        elif choice == "3":
            print("Exited")
            break
        else:
            print("Invalid choice")
if __name__ == "__main__":
    main()
