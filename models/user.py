from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from models.pet import Pet

# Request Schema
class UserCreate(SQLModel):
    name: str
    email: str
    contact: str = Field(min_length=10, max_length=10)
    address: str 

# Response Schema
class UserRead(SQLModel):
    id: int
    name: str
    email: str
    contact: str
    address: str

# DATABASE Table
class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    email: str = Field(unique=True)
    contact: str = Field(max_length=10, min_length=10)
    address: str

    pets: list["Pet"] = Relationship(back_populates="owner")


