from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Profiles(BaseModel):
    id: Any
    name: str
    gender: str


class ReadProfiles(BaseModel):
    id: Any
    name: str
    gender: str
    class Config:
        from_attributes = True




class PostProfiles(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    gender: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    gender: Optional[str]=None

    class Config:
        from_attributes = True

