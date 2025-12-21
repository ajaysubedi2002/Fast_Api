from fastapi import FastAPI, Path, HTTPException, Query
import json
from fastapi.responses import JSONResponse
from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator, computed_field
from typing import List, Dict, Optional, Annotated
 
app = FastAPI()


def load_data():
    with open ("patient.json", "r")  as file:
        data = json.load(file)
    return data
def save_data(data):    
    with open("patient.json", "w") as file:
        json.dump(data, file)  
        
def generate_patient_id(data: dict) -> str:
    if not data:
        return "p1"

    ids = [int(pid[1:]) for pid in data.keys()]
    next_id = max(ids) + 1
    return f"p{next_id}"

@app.get('/')

def get():
    return("you are welcome to Hospital management systeam ")


@app.get("/view")

def view():
    data = load_data()
    return data


@app.get("/patient/{patient_id}")

def view_patient(patient_id: str = Path(..., description = "Id of the patient", examples= "P001")):
    
    data = load_data()
    
    for patient in data["patients"]:
        if patient["patientId"] == patient_id:
            return patient
    
    raise HTTPException(status_code=404, detail="Patient doesnot extis  found")



@app.get("/sorted")
 
def get_sorted(sort_by : str = Query(..., description="sort the values by the field"), order_by: str = Query("asc", description="sort the values according to ascending or descending")):
    data = load_data()
    
    # Get valid fields from first patient's physicalStats
    if not data["patients"]:
        raise HTTPException(status_code=400, detail="No patients found")
    
    valid_fields = data["patients"][0]["physicalStats"].keys()
    
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f"Field '{sort_by}' not found. Valid fields: {list(valid_fields)}")
    
    if order_by not in ["asc", "desc"]:
        raise HTTPException(status_code=400, detail="order_by must be 'asc' or 'desc'")
    
    sort_order = True if order_by == 'desc' else False

    sorted_data = sorted(data["patients"], key=lambda x: x["physicalStats"].get(sort_by, 0), reverse=sort_order)

    return sorted_data

class Patient(BaseModel):
    name: str = Field(description="Patient name")
    age: int = Field(gt=0, lt=120)
    gender: Optional[List[str]] = Field(default=None, max_length=2)
    height: float = Field(gt=0, description="Height in meters")
    weight: int = Field(gt=0, description="Weight in kg")

    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)

    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return "Underweight"
        elif self.bmi < 24.9:
            return "Normal weight"
        elif self.bmi < 29.9:
            return "Overweight"
        else:
            return "Obesity"


      

    
@app.post("/create_patient")
def create_patient(patient: Patient):
    data = load_data()
    

    patient_id = generate_patient_id(data)

    data[patient_id] = patient.model_dump()
    save_data(data)

    return JSONResponse(status_code=201,     
        content={
            "message": "Patient created successfully",    
            "patient_id": patient_id,})