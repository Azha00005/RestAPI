from fastapi import APIRouter, Depends, HTTPException, status, Path
from typing import List
from sqlalchemy.orm import Session
from sqlalchemy import select

from src.repository import owners as repository_owners
from src.schemas import ResponseOwner, OwnerModel

router = APIRouter(
      prefix='/owners',
      tags=["owners"]
      )

@app.get("/owners", response_model=List[ResponseOwner])
async def get_owners(db: Session = Depends(get_db)):
    owners = await repository_owners
    return owners


@app.post("/owners", response_model=ResponseOwner, tags=["owners"])
async def create_owner(
     body: OwnerModel, 
     db: Session = Depends(get_db)):
    # Створення об'єкта SQLAlchemy з Pydantic моделі
    owner = Owner(**body.dict())
    
    db.add(owner)
    db.commit()
    #для получения id после вставки
    db.refresh(owner)
    return owner


@app.get("/owners/{owner_id}", response_model=ResponseOwner, tags=["owners"])
async def get_owner(
     owner_id:int = Path(..., ge=1), 
     db: Session = Depends(get_db)
     ):
    owners = db.execute(select(Owner).filter_by(id=owner_id)).scalars().first()
    if owners is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, 
                detail="Not found")
    return owners


@app.put("/owners/{owner_id}", response_model=ResponseOwner, tags=["owners"])
async def update_owners(
     body: OwnerModel, 
     owner_id:int = Path(..., ge=1), 
     db: Session = Depends(get_db)
     ):
    stmt = select(Owner).filter_by(id=owner_id)
    owner = db.execute(stmt).scalars().first()
    if owner is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, 
                detail="Not found")
    owner.email = body.email
    db.commit()
    return owner


@app.delete("/owners/{owner_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["owners"])
async def delete_owner(
     owner_id:int = Path(..., ge=1), 
     db: Session = Depends(get_db)
     ):
    owners = db.execute(select(Owner).filter_by(id=owner_id)).scalars().first()
    if owners is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, 
                detail="Not found")
    db.delete(owners)
    db.commit()
    return owners