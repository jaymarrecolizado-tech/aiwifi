from typing import Any, Dict, Optional, List
from pydantic import BaseModel
from datetime import datetime


class WifiSiteBase(BaseModel):
    site_id: str
    site_name: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    status: Optional[str] = None
    last_checked: Optional[datetime] = None
    extra_data: Optional[Dict[str, Any]] = None


class WifiSiteOut(WifiSiteBase):
    id: int

    class Config:
        orm_mode = True


class QueryRequest(BaseModel):
    query: str


class SyncResult(BaseModel):
    inserted: int
    updated: int
    processed: int