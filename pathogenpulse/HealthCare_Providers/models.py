from datetime import datetime,date
from enum import Flag, unique
from pathogenpulse import db, current_app
# from itsdangerous import TimedJSONWebSignatureSerializer as Serializer
from itsdangerous.url_safe import URLSafeTimedSerializer as Serializer
from flask_security import UserMixin, RoleMixin
from sqlalchemy import create_engine
from sqlalchemy.orm import relationship, backref
from sqlalchemy import Boolean, DateTime, Column, Integer, String, ForeignKey, Time, Float,Date

from ..Users.models import Address



class Organization(db.Model):
    #* Note: Organization refers to hospitals, Clinics, NGO or Governmental organizations
    
    __tablename__ = 'organization'  # Specify the table name
    
    id = db.Column(db.Integer(), primary_key=True)
    organization_name = db.Column(db.String(255))
    # country = db.Column(db.String(255))
    # county = db.Column(db.String(255))
    hospital_id = db.Column(db.String(20),nullable=True) #  a unique identifier for the hospital
    number_of_beds = db.Column(db.Integer(),nullable=False,default=0)# the total number of beds available in the hospital
    number_of_staff =  db.Column(db.Integer(),nullable=False,default=0)# the total number of staff (including doctors, nurses, and administrative personnel) employed by the hospital
    doctors = db.Column(db.Integer(),nullable=False,default=0)# - the doctors who work at the clinic, including their names, specialties, and contact information
    nurses  = db.Column(db.Integer(),nullable=False,default=0)# - the nurses who work at the clinic, including their names, specialties, and contact information
    specialties  =  db.Column(db.String(300),nullable=True)# the medical specialties that the hospital is equipped to handle
    insurance_accepted = db.Column(db.Boolean(),nullable=True)# the types of health insurance accepted by the hospital
    accreditation = db.Column(db.String(100),nullable=False)#  the accreditation status of the hospital (e.g. Joint Commission accreditation)
    ownership  = db.Column(db.String(16),nullable=False)# whether the hospital is privately owned or publicly owned
    datetime =  db.Column(db.Date(),nullable=False,default=datetime.utcnow)
    satisfaction_rating = db.Column(db.String(10),nullable=True)# metrics related to patient satisfaction, such as patient ratings and feedback.
    
    #? HEALTH CARE PROVIDERS TO ADDRESS (IN USERS FOLDERS / models.py)
    providers_address = db.relationship('Address',backref='providers_address',lazy=True)
    
    #? HEALTH CARE PROVIDERS TO ADDRESS (IN USERS FOLDERS / models.py)
    providers_user = db.relationship('User',backref='providers_user',lazy=True)
    
    
    def __repr__(self):
        return f"User('{self.organization_name}', '{self.hospital_id}', '{self.number_of_beds}', '{self.number_of_staff}')"



    
    
    
class Inventory(db.Model):
    #* A list of medical equipment and supplies used by the clinic.
    
    __tablename__ = 'inventory'  # Specify the table name
    id = db.Column(db.Integer(), primary_key=True)

    