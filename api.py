from fastapi import FastAPI
from pydantic import BaseModel

# Initialize app
app = FastAPI(title="MedCare Agent Query API")

# Input schema
class Query(BaseModel):
    query: str

# Core logic (replace with your real model/logic)
def doctor_realtime_voice(query: str):
    # Example mock response
    if "fever" in query.lower():
        return "You can take Paracetamol 500mg every 6 hours."
    elif "headache" in query.lower():
        return "Try Ibuprofen 400mg if not allergic."
    else:
        return "Please consult a doctor for a proper diagnosis."

# Endpoint
@app.post("/query")
async def query_api(request: Query):
    result = doctor_realtime_voice(request.query)
    return {"response": result}
