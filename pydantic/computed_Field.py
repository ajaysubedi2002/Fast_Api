from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, computed_field
from typing import List, Dict, Optional, Annotated

class patient (BaseModel):
    weight : int = Field(description="Enter the weight of the people")
    height : float = Field (description=" Enter the height of the  individuals")
    
    @ computed_field
    @property
    def  bmi(self) -> float:
        bmi = round(self.weight / (self.height**2),2)
        return bmi
    
    
# def read_patient(patient: patient):
#         print("the height of the patient is", patient.height)
#         print("the BMI of the patient is", patient.bmi)  
        
patient_info = {"weight": 100, "height": 10}

patient1 = patient(**patient_info)

# read_patient(patient1)
print("the weight of the patient is++++++++++++", patient1.weight)
    

    