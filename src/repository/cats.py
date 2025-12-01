from sqlalchemy.orm import Session
from sqlalchemy import select
from fastapi import Query, HTTPException

from src.database.models import Cat, Owner
from src.schemas import CatModel, PetStatusVaccinated



async def get_cats(db: Session, limit: int=Query(10, le=1000), offset: int = 0):
    cats = db.query(Cat).limit(limit).offset(offset).all()
    return cats

async def get_cat(cat_id: int, db: Session):
    cats = db.execute(select(Cat).filter_by(id=cat_id)).scalars().first()
    return cats

async def create_cat(body: CatModel, db:Session):
    cat = Cat(**body.dict())
    
    owner = db.query(Owner).filter(Owner.id == body.owner_id).first()
    if not owner:
         raise HTTPException(status_code=404, detail="Owner not found")
    
    db.add(cat)
    db.commit()
    #для получения id после вставки
    db.refresh(cat)
    return cat

async def update_cat(
    body: CatModel, 
    cat_id:int, 
    db: Session
    ):

    stmt = select(Cat).filter_by(id=cat_id)
    cat = db.execute(stmt).scalars().first()
    if cat:
        cat.nickname = body.nickname
        cat.age = body.age
        cat.vaccinated = body.vaccinated
        cat.description = body.description
        cat.owner_id = body.owner_id
        db.commit()
    return cat

async def remove_cat(
    cat_id:int, 
    db: Session
    ):
    cat = db.execute(select(Cat).filter_by(id=cat_id)).scalars().first()
    if  cat:
        db.delete(cat)
        db.commit()
    return cat

async def updated_vaccinated_cat(
        body: PetStatusVaccinated, 
        cat_id: int, 
        db: Session
        ):
    stmt = select(Cat).filter_by(id=cat_id)
    cat = db.execute(stmt).scalars().first()
    if cat:
        cat.vaccinated = body.vaccinated
        db.commit()
    return cat


    
