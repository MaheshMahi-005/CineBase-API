from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class ActorCreate(BaseModel):
    first_name : str
    last_name : str
class ActorResponse(BaseModel):
    actor_id:int
    first_name : str
    last_name : str
    last_update : datetime
    model_config = {"from_attributes":True}