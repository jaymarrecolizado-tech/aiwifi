from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import func
from sqlalchemy.dialects.mysql import insert as mysql_insert

from . import models


def get_sites(db: Session, status: Optional[str] = None, province: Optional[str] = None) -> List[models.WifiSite]:
    query = db.query(models.WifiSite)

    if status:
        query = query.filter(models.WifiSite.status == status)

    if province:
        # Filter province stored in extra_data JSON
        # MySQL: JSON_UNQUOTE(JSON_EXTRACT(extra_data, '$.province')) = province
        query = query.filter(
            func.JSON_UNQUOTE(func.JSON_EXTRACT(models.WifiSite.extra_data, '$.province')) == province
        )

    return query.all()


def upsert_rows(db: Session, rows: List[Dict[str, Any]]) -> Dict[str, int]:
    inserted = 0
    updated = 0

    for row in rows:
        stmt = mysql_insert(models.WifiSite).values(**row)
        update_dict = {k: stmt.inserted[k] for k in row.keys() if k != 'id'}
        ondup = stmt.on_duplicate_key_update(**update_dict)
        result = db.execute(ondup)
        # MySQL affected rows: 1 for insert, 2 for update
        rowcount = result.rowcount or 0
        if rowcount == 1:
            inserted += 1
        elif rowcount == 2:
            updated += 1

    db.commit()
    return {"inserted": inserted, "updated": updated, "processed": len(rows)}