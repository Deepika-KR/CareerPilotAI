
from services.gemini_service import test_gemini_connection

try:
    result = test_gemini_connection()
    print("SUCCESS:", result)
except Exception as error:
    print("GEMINI API ERROR:", str(error))
