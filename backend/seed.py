import os
from datetime import datetime

from app.database import SessionLocal
from app.crud import upsert_rows


def main() -> None:
    db = SessionLocal()
    rows = [
        {
            "site_id": "PH-MNL-001",
            "site_name": "Manila Plaza WiFi",
            "latitude": 14.5995,
            "longitude": 120.9842,
            "status": "active",
            "last_checked": datetime.utcnow(),
            "extra_data": {"province": "Metro Manila"},
        },
        {
            "site_id": "PH-CGY-001",
            "site_name": "Cagayan Town Center",
            "latitude": 18.1930,
            "longitude": 121.7490,
            "status": "inactive",
            "last_checked": datetime.utcnow(),
            "extra_data": {"province": "Cagayan"},
        },
        {
            "site_id": "PH-CEB-001",
            "site_name": "Cebu IT Park",
            "latitude": 10.3290,
            "longitude": 123.9030,
            "status": "active",
            "last_checked": datetime.utcnow(),
            "extra_data": {"province": "Cebu"},
        },
        {
            "site_id": "PH-DVO-001",
            "site_name": "Davao City Center",
            "latitude": 7.1907,
            "longitude": 125.4553,
            "status": "maintenance",
            "last_checked": datetime.utcnow(),
            "extra_data": {"province": "Davao del Sur"},
        },
    ]

    result = upsert_rows(db, rows)
    print(f"Seed completed: {result}")


if __name__ == "__main__":
    main()