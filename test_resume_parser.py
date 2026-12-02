
from pathlib import Path
from types import SimpleNamespace

from services.resume_parser import extract_resume_text


# Change this to the path of your sample resume
resume_path = Path("sample_resume.pdf")

if not resume_path.exists():
    print("Please place a sample_resume.pdf in the project root.")
else:
    file_data = resume_path.read_bytes()

    uploaded_file = SimpleNamespace(
        name=resume_path.name,
        getvalue=lambda: file_data
    )

    try:
        text = extract_resume_text(uploaded_file)

        print("\nRESUME PARSER SUCCESSFUL")
        print("-" * 40)
        print("Extracted characters:", len(text))
        print("\nExtracted resume content:\n")
        print(text[:3000])

    except Exception as error:
        print("RESUME PARSER ERROR:", error)
