import os
from typing import Dict, List, Any
from datetime import datetime

import gspread
from sqlalchemy.orm import Session

from app import crud


KNOWN_FIELDS = {
    'site_id', 'site_name', 'latitude', 'longitude', 'status', 'last_checked'
}


def _parse_datetime(value: Any):
    if value in (None, ''):
        return None
    if isinstance(value, datetime):
        return value
    # Try common formats
    for fmt in ('%Y-%m-%d %H:%M:%S', '%Y-%m-%d', '%m/%d/%Y', '%m/%d/%Y %H:%M'):
        try:
            return datetime.strptime(str(value), fmt)
        except ValueError:
            continue
    return None


def sync_google_sheet(db: Session) -> Dict[str, int]:
    creds_path = os.getenv('GOOGLE_SHEETS_CREDENTIALS_JSON')
    sheet_id = os.getenv('GOOGLE_SHEET_ID')
    sheet_range = os.getenv('GOOGLE_SHEET_RANGE', 'Sheet1!A1:Z1000')

    if not creds_path or not os.path.exists(creds_path):
        raise RuntimeError('Service account JSON not found. Set GOOGLE_SHEETS_CREDENTIALS_JSON')
    if not sheet_id:
        raise RuntimeError('GOOGLE_SHEET_ID is not set')

    gc = gspread.service_account(filename=creds_path)
    sh = gc.open_by_key(sheet_id)
    ws = sh.sheet1 if '!' not in sheet_range else sh.worksheet(sheet_range.split('!')[0])
    records = ws.get_all_records()  # List[Dict[str, Any]]

    rows: List[Dict[str, Any]] = []
    for rec in records:
        # Normalize keys to lower snake
        norm: Dict[str, Any] = {}
        extra: Dict[str, Any] = {}
        for k, v in rec.items():
            key = str(k).strip()
            key_norm = key.lower().replace(' ', '_')
            if key_norm in KNOWN_FIELDS:
                norm[key_norm] = v
            else:
                extra[key_norm] = v

        # Cast known fields
        if 'latitude' in norm:
            try:
                norm['latitude'] = float(norm['latitude']) if norm['latitude'] != '' else None
            except Exception:
                norm['latitude'] = None
        if 'longitude' in norm:
            try:
                norm['longitude'] = float(norm['longitude']) if norm['longitude'] != '' else None
            except Exception:
                norm['longitude'] = None
        if 'last_checked' in norm:
            norm['last_checked'] = _parse_datetime(norm['last_checked'])

        norm['extra_data'] = extra
        rows.append(norm)

    return crud.upsert_rows(db, rows)