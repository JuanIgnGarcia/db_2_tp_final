from pydantic import BaseModel, Field
from typing import Optional, List

class PlayerCharacter(BaseModel):
    Player: str
    Name: str
    Race: str
    Level: int = Field(..., ge=1, le=20)
    Class: List[str] = Field(default_factory=list)
    Subclass: Optional[List[str]]
    Type_of_pj: str = Field(..., example="Combate")
    Feats: List[str] = Field(default_factory=list)
    Spells: List[str] = Field(default_factory=list)
    Magic_items: List[str] = Field(default_factory=list)
    State: str = Field(..., example="Vivo")
    Played_sessions: int = Field(..., ge=0)
    Reason_of_death: Optional[str] = None
    Reason_of_retirement: Optional[str] = None