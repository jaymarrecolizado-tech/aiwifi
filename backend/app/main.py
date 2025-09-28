import os
from typing import List, Optional

from fastapi import FastAPI, Depends, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from .database import get_db, engine
from . import models, schemas, crud, nl_query
from .reports import report_utils
from sync.google_sheets_sync import sync_google_sheet


models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI-Powered Dashboard for Free Wi-Fi")

allowed_origins = os.getenv('ALLOWED_ORIGINS', 'http://localhost:5173,http://localhost:5174')
origins = [o.strip() for o in allowed_origins.split(',') if o.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post('/sync', response_model=schemas.SyncResult)
def sync_endpoint(db: Session = Depends(get_db)):
    result = sync_google_sheet(db)
    return result


@app.get('/sites', response_model=List[schemas.WifiSiteOut])
def list_sites(
    status: Optional[str] = Query(default=None),
    province: Optional[str] = Query(default=None),
    db: Session = Depends(get_db),
):
    sites = crud.get_sites(db, status=status, province=province)
    return sites


@app.get('/report')
def report(
    format: str = Query(default='csv', regex='^(csv|excel|pdf)$'),
    status: Optional[str] = Query(default=None),
    province: Optional[str] = Query(default=None),
    db: Session = Depends(get_db),
):
    sites = crud.get_sites(db, status=status, province=province)
    filename = f"wifi_sites_report.{ 'csv' if format=='csv' else 'xlsx' if format=='excel' else 'pdf' }"
    if format == 'csv':
        content = report_utils.generate_csv(sites)
        media = 'text/csv'
    elif format == 'excel':
        content = report_utils.generate_excel(sites)
        media = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    else:
        content = report_utils.generate_pdf(sites)
        media = 'application/pdf'

    return StreamingResponse(iter([content]), media_type=media, headers={
        'Content-Disposition': f'attachment; filename="{filename}"'
    })


@app.post('/query', response_model=List[schemas.WifiSiteOut])
def query(data: schemas.QueryRequest, db: Session = Depends(get_db)):
    filters = nl_query.parse_natural_language(data.query)
    sites = crud.get_sites(db, status=filters.get('status'), province=filters.get('province'))
    return sites