
from pathlib import Path
from types import SimpleNamespace

from services.resume_parser import extract_resume_text
from services.gemini_service import analyze_resume


resume_path = Path("sample_resume.pdf")

if not resume_path.exists():
    print("Please add sample_resume.pdf to the project root.")
else:
    file_data = resume_path.read_bytes()

    uploaded_file = SimpleNamespace(
        name=resume_path.name,
        getvalue=lambda: file_data
    )

    try:
        print("Step 1: Extracting resume text...")

        resume_text = extract_resume_text(uploaded_file)

        print("Step 2: Sending resume to Gemini...")

        result = analyze_resume(resume_text)

        print("\nAI RESUME ANALYSIS SUCCESSFUL")
        print("=" * 40)

        print("Candidate Role:", result["candidate_role"])
        print("Resume Score:", result["resume_score"], "/100")
        print("Experience:", result["experience_summary"])

        print("\nSkills:")
        for skill in result["skills"]:
            print("-", skill)

        print("\nStrengths:")
        for item in result["strengths"]:
            print("-", item)

        print("\nSkill Gaps:")
        for item in result["missing_skills"]:
            print("-", item)

        print("\nImprovements:")
        for item in result["improvements"]:
            print("-", item)

    except Exception as error:
        print("\nAI ANALYSIS ERROR:", str(error))
