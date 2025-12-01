from sqlalchemy.orm import Session

from src.database.models import Owner

async def get_owners(db: Session):
    owners = db.query(Owner).all()
    return owners