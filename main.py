"""
# Job Agent Romania
Building AI course project

## Summary
Job Agent Romania is an AI assistant that helps people in Romania find real jobs
that match their skills, explains job ads in simple language, and guides them
step by step through applying, without needing advanced digital skills.

## Background
Many people in Romania struggle to find a suitable job. Job ads are often written
in complicated language, with unclear requirements, and many people do not know
how to write a CV or how to apply online.

## Data and AI techniques
- Natural Language Processing to understand job ads and CVs
- Embeddings to match a person's skills with the skills from a job ad
- A large language model to explain job ads in simple language
- Classification to suggest the most suitable job categories

## Challenges
This project does not guarantee hiring. It does not check if a job ad is fake,
it can only warn about suspicious ads. Always verify salary, location and
requirements on the official job page.

## Acknowledgments
Created for the Building AI course by University of Helsinki and Reaktor.
"""

# --- DATA: example of public job ads ---
JOBS = [
    {
        "title": "Rolling Mill Operator - Galati",
        "location": "Galati",
        "salary": "4500-5500 lei",
        "skills": ["rolling mill", "metallurgy", "steel", "teamwork", "shifts"],
        "simple_explanation": "You work at the rolling mill, where steel sheets are produced. You must be careful, follow safety rules and work in a team.",
        "suspicious": False,
    },
    {
        "title": "Maintenance Electrician - Galati",
        "location": "Galati",
        "salary": "5000-6000 lei",
        "skills": ["electricity", "repairs", "maintenance", "reading diagrams"],
        "simple_explanation": "You repair and check electrical installations in the factory. You need basic electricity knowledge and attention to safety.",
        "suspicious": False,
    },
    {
        "title": "Computer Operator - Bucharest",
        "location": "Bucharest",
        "salary": "4000-4800 lei",
        "skills": ["computer", "excel", "word", "data entry"],
        "simple_explanation": "You work on a computer, enter data, make tables in Excel and answer emails.",
        "suspicious": False,
    },
    {
        "title": "Work from home - Earn 10000 euro / month - NO EXPERIENCE",
        "location": "Anywhere",
        "salary": "10000 euro - pay a fee in advance",
        "skills": ["computer"],
        "simple_explanation": "WARNING! Suspicious ad.",
        "suspicious": True,
    },
]

def simple_match(user_text, job_skills):
    """Simulated Embeddings + NLP: match user skills with job skills."""
    user_text = user_text.lower()
    score = 0
    matched = []
    for skill in job_skills:
        if skill in user_text:
            score += 1
            matched.append(skill)
    return score, matched

def check_suspicious(job):
    """Warning for fake ads - does not guarantee, only warns."""
    if job["suspicious"]:
        return "WARNING: Suspicious ad! Do not pay any fee in advance. Check the official page."
    if "10000" in job["salary"] or "pay a fee" in job["salary"].lower():
        return "WARNING: Salary too high, asks for payment in advance. Possibly fake."
    return "This ad looks normal, but always verify on the official page."

def make_cv(name, skills, experience):
    """Helps writing a CV in simple language."""
    return f"""
--- CV - {name} ---
Skills: {skills}
Experience: {experience}
Objective: I am looking for a stable job in Romania, where I can use what I know.
Advice: Send your CV only on the official website of the employer.
"""

def main():
    print("=" * 50)
    print("JOB AGENT ROMANIA - AI Assistant for jobs")
    print("=" * 50)
    print("I help you find 3 suitable jobs, in simple language.")
    print("I do not guarantee hiring. Always check salary and location officially.")
    print()
    name = input("What is your name? ")
    user_skills = input("What can you do? Example: rolling mill, metallurgy, computer: ")
    city = input("Where do you live? Example: Galati: ")
    experience = input("What experience do you have? Example: 35 years rolling mill: ")

    # Classification + Matching
    results = []
    for job in JOBS:
        score, matched = simple_match(user_skills, job["skills"])
        if city.lower() in job["location"].lower():
            score += 1
        results.append((score, job, matched))

    results.sort(key=lambda x: x[0], reverse=True)

    print(f"\n--- Top 3 jobs for you, {name} ---")
    shown = 0
    for score, job, matched in results:
        if shown >= 3:
            break
        if score == 0 and not job["suspicious"]:
            continue
        shown += 1
        print(f"\n{shown}. {job['title']}")
        print(f"   Location: {job['location']} | Announced salary: {job['salary']}")
        print(f"   What it means, in simple words: {job['simple_explanation']}")
        print(f"   Matched skills: {', '.join(matched) if matched else 'no exact match, but you can learn'}")
        print(f"   {check_suspicious(job)}")

    if shown == 0:
        print("\nNo exact match found. Try to write more skills.")

    # CV Help
    print("\n--- CV Help ---")
    print(make_cv(name, user_skills, experience))
    print("Next step: 1. Choose a job  2. Check on the official page  3. Send your CV")
    print("\nGood luck! A good job changes a whole life.")

if __name__ == "__main__":
    main()
