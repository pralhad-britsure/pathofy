from fastapi import FastAPI, Depends, Query, APIRouter
from sqlalchemy.orm import Session
from typing import List, Optional

from src.database import get_db
from src.schema.pathologist import PathologistResponse, MatchResponse, StatusEnum
from src.service.pathologist import get_pathologists,get_matching_pathologists

router = APIRouter(tags=["Pathologist Search"])


@router.get("/pathologists/", response_model=List[PathologistResponse])
def read_pathologists(
    full_name: Optional[str] = Query(None),
    city: Optional[str] = Query(None),
    district: Optional[str] = Query(None),
    state: Optional[str] = Query(None),
    status: Optional[StatusEnum] = Query(None),
    page: int = Query(1, ge=1),
    db: Session = Depends(get_db)
):
    return get_pathologists(db=db,full_name=full_name,city=city,district=district,state=state,status=status, page=page,limit=10)

@router.get("/pathologists/{pathologist_id}")
def match_pathologists(pathologist_id: int, db: Session = Depends(get_db)):
    base_record, matches = get_matching_pathologists(pathologist_id, db)
    response = {"base_record": base_record}

    if matches:
        response["matches"] = matches

    return response
