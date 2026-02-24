from pydantic import BaseModel,EmailStr,computed_field
from typing import List,Dict 


class Patient(BaseModel):

    name:str 
    email: EmailStr 
    age: int 
    weight: float #kg 
    height: float #mtr 
    married: bool 
    allergies: List[str]
    contact_details: Dict[str,str]

    @computed_field 
    @property
    def bmi(self) -> float:
        bmi=round(self.weight/(self.height**2),2)