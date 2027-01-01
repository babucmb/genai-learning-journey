# Program-3:- Trace the ERROR  over the langsmith

import os
from dotenv import load_dotenv
from langsmith import traceable

load_dotenv()
os.environ["LANGSMITH_PROJECT"]="DS20_Student_3"

@traceable
def student_records(name, marks):
    if marks <0 or marks >100:
        raise ValueError("Marks cannot be Negative and more than 100")
    if marks>80:
        feedback="{name} Congratulations"
    else:
        feedback=f"{name} Need Improvement"

    return feedback

result =student_records("Ajay",-90)
print(result)
