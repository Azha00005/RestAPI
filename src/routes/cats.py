from fastapi import APIRouter, Depends, HTTPException, status, Path, Query
from typing import List
from sqlalchemy.orm import Session
from sqlalchemy import select

from src.repository import cats  as repository_cats
from src.schemas import ResponseCat, CatModel, PetStatusVaccinated
from src.database.connect import get_db 
from src.database.models import Cat, Owner 

router = APIRouter(
      prefix='/cats',
      tags=["cats"]
      )


@router.get("/", response_model=List[ResponseCat])
async def get_cats(limit: int=Query(10, le=1000), offset: int = 0, db: Session = Depends(get_db)):
    cats = await repository_cats.get_cats(limit, offset, db)
    return cats


@router.post("/", response_model=ResponseCat, status_code=status.HTTP_201_CREATED)
async def create_cats(
     body: CatModel, 
     db: Session = Depends(get_db)):
    # Створення об'єкта SQLAlchemy з Pydantic моделі
    cats = await repository_cats.create_cat(body, db)

    return cats


@router.get("/{cats_id}", response_model=ResponseCat)
async def get_cat(
     cat_id:int = Path(..., ge=1), 
     db: Session = Depends(get_db)
     ):
    cats = await repository_cats.get_cat(cat_id, db)
    if cats is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, 
                detail="Not found")
    return cats


@router.put("/{cats_id}", response_model=ResponseCat)
async def update_cats(
     body: CatModel, 
     cat_id:int = Path(..., ge=1), 
     db: Session = Depends(get_db)
     ):
    cats = await repository_cats.update_cat(body, db)
    if cats is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, 
                detail="Not found")
    return cats


@router.delete("/{cats_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_cats(
     cat_id:int = Path(..., ge=1), 
     db: Session = Depends(get_db)
     ):
    cats = await repository_cats.remove_cat(cat_id, db)
    if cats is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, 
                detail="Not found")
    return cats 





@router.patch("/{cats_id}", response_model=ResponseCat)
async def update_cats(
     body: PetStatusVaccinated, 
     cat_id:int = Path(..., ge=1), 
     db: Session = Depends(get_db)
     ):
    cats = await repository_cats.updated_vaccinated_cat(body, cat_id, db)
    if cats is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, 
                detail="Not found")
    return 