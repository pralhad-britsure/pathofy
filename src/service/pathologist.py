from sqlalchemy.orm import Session
from typing import Optional, List
from fastapi import HTTPException
from src.model.pathologist import Pathologist


def get_pathologists(
    db: Session,
    full_name: Optional[str],
    city: Optional[str],
    district: Optional[str],
    state: Optional[str],
    status: Optional[str],
    page: int = 1,
    limit: int = 10
) -> List[Pathologist]:
    query = db.query(Pathologist)

    if full_name:
        query = query.filter(Pathologist.full_name.ilike(f"%{full_name}%"))
    if city:
        query = query.filter(Pathologist.city.ilike(f"%{city}%"))
    if district:
        query = query.filter(Pathologist.district.ilike(f"%{city}%"))
    if state:
        query = query.filter(Pathologist.state.ilike(f"%{state}%"))
    if status:
        query = query.filter(Pathologist.status == status)

    offset = (page - 1) * limit
    return query.offset(offset).limit(limit).all()





def get_matching_pathologists(pathologist_id: int, db: Session):
    # Fetch the base record
    base_record = db.query(Pathologist).filter(Pathologist.id == pathologist_id).first()
    if not base_record:
        raise HTTPException(status_code=404, detail="Pathologist not found")

    # Find matching records
    matches = db.query(Pathologist).filter(
        Pathologist.id != pathologist_id,
        Pathologist.full_name == base_record.full_name,
        Pathologist.city == base_record.city,
        Pathologist.district == base_record.district,
        Pathologist.pincode == base_record.pincode
    ).all()

    return base_record, matches
