from sqlalchemy import Column, Integer, String, Text, Date
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Pathologist(Base):
    __tablename__ = "pathologist"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    full_name = Column(String(255), nullable=True)
    professional_title = Column(String(255), nullable=True)
    address = Column(Text, nullable=True)
    city = Column(String(150), nullable=True)
    district = Column(String(150), nullable=True)
    state = Column(String(150), nullable=True)
    pincode = Column(String(20), nullable=True)
    current_practice_name = Column(String(255), nullable=True)
    current_practice_address = Column(Text, nullable=True)
    contact_number = Column(String(50), nullable=True)
    email = Column(String(255), nullable=True)
    website = Column(String(255), nullable=True)
    license_expiry_date = Column(Date, nullable=True)
    reg_number = Column(String(100), nullable=True)
    reg_date = Column(Date, nullable=True)
    association_position = Column(String(255), nullable=True)
    disciplinary_actions = Column(Text, nullable=True)
    status = Column(String(100), nullable=True)
    professional_associations = Column(Text, nullable=True)
