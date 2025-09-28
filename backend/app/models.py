from sqlalchemy import Column, Integer, String, DateTime, DECIMAL, UniqueConstraint, Index
from sqlalchemy.orm import declarative_base
from sqlalchemy.dialects.mysql import JSON as MYSQL_JSON


Base = declarative_base()


class WifiSite(Base):
    __tablename__ = 'wifi_sites'

    id = Column(Integer, primary_key=True, autoincrement=True)
    site_id = Column(String(255), nullable=False, unique=True)
    site_name = Column(String(255), nullable=True)
    latitude = Column(DECIMAL(10, 6), nullable=True)
    longitude = Column(DECIMAL(10, 6), nullable=True)
    status = Column(String(50), nullable=True)
    last_checked = Column(DateTime, nullable=True)
    extra_data = Column(MYSQL_JSON, nullable=True)

    __table_args__ = (
        UniqueConstraint('site_id', name='uq_wifi_site_site_id'),
        Index('idx_wifi_status', 'status'),
    )