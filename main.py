from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Simple CRM Backend")


class InteractionCreate(BaseModel):
    doctor_name: str
    notes: str
    date: str


class InteractionUpdate(BaseModel):
    id: int
    doctor_name: str
    notes: str
    date: str


interactions: List[dict] = []
next_id = 1


@app.get("/")
def home():
    return {"message": "Simple CRM FastAPI backend is running"}


@app.get("/all")
def get_all_interactions():
    return {"interactions": interactions}


@app.post("/log")
def log_interaction(data: InteractionCreate):
    global next_id

    new_interaction = {
        "id": next_id,
        "doctor_name": data.doctor_name,
        "notes": data.notes,
        "date": data.date,
    }

    interactions.append(new_interaction)
    next_id += 1

    return {
        "message": "Interaction saved successfully",
        "interaction": new_interaction,
    }


@app.put("/edit")
def edit_interaction(data: InteractionUpdate):
    for item in interactions:
        if item["id"] == data.id:
            item["doctor_name"] = data.doctor_name
            item["notes"] = data.notes
            item["date"] = data.date

            return {
                "message": "Interaction updated successfully",
                "interaction": item,
            }

    raise HTTPException(status_code=404, detail="Interaction not found")


# Run with:
# uvicorn crm_fastapi_backend:app --reload
