from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from models.user import User

class Pet(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    breed: str
    age: int
    pet_type: str
    adoption_fee: int
    is_adopted: bool = Field(default=False)

    user_id: int = Field(foreign_key="user.id")

    owner: Optional["User"] = Relationship(back_populates="pets")

# request body for creating a pet
class PetCreate(SQLModel):
    name: str
    breed: str
    age: int
    pet_type: str
    adoption_fee: int
    user_id: int

# response body
class PetRead(SQLModel):
    id: int
    name: str
    breed: str
    age: int
    pet_type: str
    adoption_fee: int
    is_adopted: bool
    user_id: int

class PetUpdate(SQLModel):
    name: Optional[str] = None
    breed: Optional[str] = None
    age: Optional[int] = None
    pet_type: Optional[str] = None
    adoption_fee: Optional[int] = None
    is_adopted: Optional[bool] = None
