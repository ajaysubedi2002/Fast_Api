from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: Annotated[str, Field(max_length=50, title='Name of the patient', description='Give the name of the patient in less than 50 chars', examples=['Nitish', 'Amit'])]
    email: EmailStr
    linkedin_url: AnyUrl
    age: int = Field(gt=0, lt=120)
    weight: Annotated[float, Field(gt=0, strict=True)]
    married: Annotated[bool, Field(default=None, description='Is the patient married or not')]
    allergies: Annotated[Optional[List[str]], Field(default=None, max_length=5)]
    contact_details: Dict[str, str]
    
    @model_validator(mode = "after")
    def model_validator(cls, model):
        if  model.age > 60 and "emergency" not in model.contact_details:
            raise ValueError("you must have the emergency contact  ")
        return model
    
    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        domain = value.split('@')[-1]
        valid_values = ['gmail.com', 'yahoo.com', 'outlook.com',"np.com"]
        if domain not in valid_values:
            raise ValueError('Email domain must be gmail.com,np.com yahoo.com, or outlook.com')
        return value
    
    
    @field_validator('name')
    @classmethod
    def name_validator (cls, value):
        return  value.upper()
        
        


def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print(patient.email)
    print('updated')

patient_info = {'name':'sdf', 'email':'abc@np.com', 'linkedin_url':'http://linkedin.com/1322', 'age': 12, 'weight': 75.2,'contact_details':{'phone':'2353462'}}

patient1 = Patient(**patient_info)

update_patient_data(patient1)