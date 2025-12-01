from pydantic import BaseModel, EmailStr, Field



class OwnerModel(BaseModel):
    email:EmailStr

class ResponseOwner(BaseModel):
    """Схема для вихідних даних (відповідь API)."""
    id : int
    email: EmailStr

    class Config:
        from_attributes = True
    


#Модель для создания
class CatModel(BaseModel):
     nickname: str = Field('Barsil', min_length=3, max_length=10)
     age: int = Field(1, ge=1, le=20)
     vaccinated: bool=False
     description: str
     owner_id: int = Field(1, ge=1)

#модкль для ОТВЕТА
class ResponseCat(BaseModel):
     id: int =1 
     nickname: str
     age: int
     vaccinated: bool
     description: str
     owner: ResponseOwner

     class Config:
        from_attributes = True



class PetStatusVaccinated(BaseModel):
     vaccinated: bool