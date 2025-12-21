from fastapi import FastAPI, Path, HTTPException, Query
import json
from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator, computed_field
from typing import List, Dict, Optional, Annotated
 
app = FastAPI()


def load_data():
    with open("patient.json", "r") as file:
        data = json.load(file)
    return data


class Patient(BaseModel):
    name: str = Field(description="Enter the name of the patient")
    age: int = Field(gt=0, lt=120, description="Enter the age of the patient")
    gender: Optional[List[str]] = Field(default=None, max_length=2, description="Enter the gender of the patient")
    height: float = Field(gt=0, description="Enter the height of the individuals")
    weight: int = Field(gt=0, description="Enter the weight of the people")  
    
    @computed_field
    @property   
    def bmi(self) -> float:
        bmi = round(self.weight / (self.height**2), 2)
        return bmi

    
@app.post("/create_patient")
def create_patient(patient: Patient):
    data = load_data()
    patient_id = len(data) + 1
    patient_data = patient.model_dump()
    data[str(patient_id)] = patient_data
    with open("patient.json", "w") as file:
        json.dump(data, file, indent=4)
    return {"message": "Patient created successfully", "patient_id": patient_id, "patient_data": patient_data}






