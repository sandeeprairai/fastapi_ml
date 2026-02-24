from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated


class Patient(BaseModel):

    name: Annotated[str, Field(
        max_length=50, title='Name of the Patient', description='Give the name of  patient in less than 50 chars',
        examples=['Nitish','Amit'])]
    email: EmailStr
    linkedin_url: AnyUrl
    age: int = Field(gt=0, lt=120)
    weight: Annotated[float,Field(gt=0,strict=True)]
    married: Annotated[bool,Field(default=None,description='is the Person is married or not ')]
    allergies: Optional[List[str]] = Field(default=None,max_length=5)
    contact_details: Dict[str, str]


def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print('inserted')


def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print('updated')


patient_info = {'name': 'Rai', 'age': 40, 'email': 'abc@gmail.com', 'linkedin_url': 'http://linkedlin.com/5432', 'weight': 75.2, 'married': True, 'allergies': ['pollen', 'dust'],
                'contact_details': {'phone': '2353627'}}

patient1 = Patient(**patient_info)

# insert_patient_data(patient1)
update_patient_data(patient1)


 




