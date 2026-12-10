from fastapi import Depends, HTTPException, APIRouter, Query
from sqlmodel import Session, select
from database import get_session
from models.pet import Pet, PetCreate, PetRead, PetUpdate

from auth import verify_api_key
from models.user import User
from typing import Optional
router = APIRouter(prefix="/pets",tags=["pets"])

@router.get("/",response_model=list[PetRead])
def list_pets(
    name: Optional[str] = Query(default=None),
    breed: Optional[str] = Query(default=None),
    age: Optional[int] = Query(default=None),
    pet_type: Optional[str] = Query(default=None),
    adoption_fee: Optional[int] = Query(default=None),
    is_adopted: Optional[bool] = Query(default=None),
    session: Session = Depends(get_session)
):
    query = select(Pet)

    if name:
        query = query.where(Pet.name.contains(name))
    if breed:
        query = query.where(Pet.breed.contains(breed))
    if age is not None:
        query = query.where(Pet.age == age)
    if pet_type:
        query = query.where(Pet.pet_type == pet_type)
    if adoption_fee is not None:
        query = query.where(Pet.adoption_fee == adoption_fee)
    if is_adopted is not None:
        query = query.where(Pet.is_adopted == is_adopted)

    Pets = session.exec(query).all()
    return Pets

@router.post("/",response_model=PetRead)
def create_Pet(
    pet_date: PetCreate,
    session: Session = Depends(get_session),
    api_key: str = Depends(verify_api_key)
):
    pet = Pet.model_validate(pet_date)
    session.add(pet)
    session.commit()
    session.refresh(pet)
    return pet

@router.patch("/{pet_id}", response_model=PetRead)
def update_pet(
    pet_id: int,
    updates: PetUpdate,
    session: Session = Depends(get_session),
    api_key: str = Depends(verify_api_key)
):
    pet = session.get(Pet, pet_id)
    if not pet:
        raise HTTPException(status_code=404, detail="Pet not found")

    pet_data = updates.model_dump(exclude_unset=True)
    for key, value in pet_data.items():
        setattr(pet, key,value)
    session.add(pet)
    session.commit()
    session.refresh(pet)
    return pet

@router.patch("/{pet_id}/adopt",response_model=PetRead)
def mark_pet_as_adopted(
    pet_id: int,
    session: Session = Depends(get_session),
    api_key: str = Depends(verify_api_key)
):
    pet = session.get(Pet, pet_id)
    if not pet:
        raise HTTPException(status_code=404, detail="Pet not found")

    pet.is_adopted = True
    session.add(pet)
    session.commit()
    session.refresh(pet)
    return pet