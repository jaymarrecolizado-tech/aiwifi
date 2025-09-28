from io import BytesIO
from typing import List

from .. import models


def to_dataframe(sites: List[models.WifiSite]):
    import pandas as pd  # defer heavy import until needed
    data = []
    for s in sites:
        data.append({
            'id': s.id,
            'site_id': s.site_id,
            'site_name': s.site_name,
            'latitude': float(s.latitude) if s.latitude is not None else None,
            'longitude': float(s.longitude) if s.longitude is not None else None,
            'status': s.status,
            'last_checked': s.last_checked.isoformat() if s.last_checked else None,
            'extra_data': s.extra_data or {},
        })
    df = pd.DataFrame(data)
    return df


def generate_csv(sites: List[models.WifiSite]) -> bytes:
    df = to_dataframe(sites)
    return df.to_csv(index=False).encode('utf-8')


def generate_excel(sites: List[models.WifiSite]) -> bytes:
    import pandas as pd  # defer heavy import until needed
    df = to_dataframe(sites)
    buf = BytesIO()
    with pd.ExcelWriter(buf, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='WiFi Sites')
    return buf.getvalue()


def generate_pdf(sites: List[models.WifiSite]) -> bytes:
    from reportlab.lib import colors  # defer heavy import until needed
    from reportlab.lib.pagesizes import LETTER
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet

    df = to_dataframe(sites)
    buf = BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=LETTER)
    elements = []
    styles = getSampleStyleSheet()
    elements.append(Paragraph('WiFi Sites Report', styles['Title']))
    elements.append(Spacer(1, 12))
    elements.append(Paragraph(f'Total Sites: {len(df)}', styles['Normal']))
    elements.append(Spacer(1, 12))

    # Build table
    header = list(df.columns)
    data = [header] + df.fillna('').values.tolist()
    table = Table(data, repeatRows=1)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('GRID', (0, 0), (-1, -1), 0.25, colors.grey),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.whitesmoke, colors.white]),
    ]))
    elements.append(table)

    doc.build(elements)
    return buf.getvalue()