from fastapi import APIRouter, Depends, HTTPException, status, Path
from typing import List
from sqlalchemy.orm import Session
from sqlalchemy import select

from src.repository import owners as repository_owners
from src.schemas import ResponseOwner, OwnerModel
from src.database import get_db  # Add this import for get_db dependency

router = APIRouter(
      prefix='/owners',
      tags=["owners"]
      )

@router.get("/", response_model=List[ResponseOwner])
async def get_owners(db: Session = Depends(get_db)):
    owners = await repository_owners
    return owners


@router.post("/", response_model=ResponseOwner)
async def create_owner(
     body: OwnerModel, 
     db: Session = Depends(get_db)):
    # Створення об'єкта SQLAlchemy з Pydantic моделі
    owner = await repository_owners.create_owner(body, db)
    return owner


@router.get("/{owner_id}", response_model=ResponseOwner)
async def get_owner(
     owner_id:int = Path(..., ge=1), 
     db: Session = Depends(get_db)
     ):
    owners = repository_owners.get_owner(owner_id, db)
    if owners is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, 
                detail="Not found")
    return owners


@router.put("/{owner_id}", response_model=ResponseOwner)
async def update_owners(
     body: OwnerModel, 
     owner_id:int = Path(..., ge=1), 
     db: Session = Depends(get_db)
     ):
    owner = await repository_owners.update_owner(body, owner_id, db)
    if owner is None:
         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Not found")
    return owner


@router.delete("/{owner_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_owner(
     owner_id:int = Path(..., ge=1), 
     db: Session = Depends(get_db)
     ):
    owners = await repository_owners.remove_owner(owner_id, db)
    if owners is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, 
                detail="Not found")
    db.delete(owners)
    db.commit()
    return owners