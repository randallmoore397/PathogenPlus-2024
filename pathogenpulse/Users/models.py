from datetime import datetime,date
from enum import Flag, unique
from pathogenpulse import db, current_app
# from itsdangerous import TimedJSONWebSignatureSerializer as Serializer
from itsdangerous.url_safe import URLSafeTimedSerializer as Serializer
from flask_security import UserMixin, RoleMixin
from sqlalchemy import create_engine
from sqlalchemy.orm import relationship, backref
from sqlalchemy import Boolean, DateTime, Column, Integer, String, ForeignKey, Time, Float,Date

# from ..HealthCare_Providers.models import Organization


roles_users = db.Table('roles_users',
        db.Column('user_id', db.Integer(), db.ForeignKey('user.id')),
        db.Column('role_id', db.Integer(), db.ForeignKey('role.id')))

class Role(db.Model, RoleMixin):
    id = db.Column(db.Integer(), primary_key=True)
    name = db.Column(db.String(80), unique=True)
    description = db.Column(db.String(255))



class User(db.Model, UserMixin):
    __tablename__ = 'user'  # Specify the table name
    
    id = db.Column(db.Integer(), primary_key=True)
    user_id = db.Column(db.String(100), unique=True)
    email = db.Column(db.String(255),unique=True)
    password = db.Column(db.String(100))
    first_name = db.Column(db.String(100), nullable=False)
    middle_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    date_of_birth = db.Column(db.Date)
    gender = db.Column(db.String(10))
    profile_picture = db.Column(db.String(255))
    user_type = db.Column(db.String(50))
    
    active = db.Column(db.Boolean())
    confirmed_at = db.Column(db.DateTime())
    current_login_at = db.Column(db.DateTime())
    last_login_at = Column(DateTime())
    last_login_ip = Column(String(100))
    current_login_ip = Column(String(100))
    login_count = Column(Integer)
    registration_date = db.Column(db.DateTime(),nullable=False,default=datetime.utcnow)

    # Database relationships
    roles = db.relationship('Role', secondary=roles_users,backref=db.backref('roles', lazy='dynamic'))
    
    # #? USER TO ADDRESS
    user_address = db.relationship('Address',backref='user_address',lazy=False)
    #? USER TO DOCTOR
    user_doctor = db.relationship('Doctor',backref='user_doctor',lazy=True)
    #? USER TO PATIENT
    user_patient = db.relationship('Patient',backref='user_patient',lazy=True)

    user_organization = db.Column(db.Integer,db.ForeignKey('organization.id'),nullable=True)
        
    def __repr__(self):
        return f"User('{self.first_name} {self.lsat_name}', '{self.email}', '{self.role}')"

    

class Address(db.Model):
    __tablename__ = 'address'  # Specify the table name
    
    id = db.Column(db.Integer(), primary_key=True)
    country = db.Column(db.String(255))
    county = db.Column(db.String(255))
    city_town = db.Column(db.String(255))
    address_one = db.Column(db.String(255))
    address_two = db.Column(db.String(255))
    email_address = db.Column(db.String(255))
    phone_number_one = db.Column(db.String(50))
    phone_number_two = db.Column(db.String(50))
    emergency_contact = db.Column(db.String(50))
    website = db.Column(db.String(100))# the hospital's website URL
    facebook = db.Column(db.String(600))
    twitter = db.Column(db.String(600))
    linkedin = db.Column(db.String(600))
    instagram = db.Column(db.String(600))
    
    #! ADDRESS TO USER
   
    
    # #? ADDRESS TO HEALTH CARE PROVIDER (IN HealthCare_Providers FOLDER /models.py)
    address_provider = db.Column(db.Integer,db.ForeignKey('organization.id'),nullable=False)
    
    address_user = db.Column(db.Integer,db.ForeignKey('user.id'),nullable=True)
    
        
    
    def __repr__(self):
        return f"User('{self.country} {self.county}', '{self.city_town}', '{self.phone_number_one}')"
    
    
    

class Doctor(db.Model):
    __tablename__ = 'doctor'  # Specify the table name
    
    id = db.Column(db.Integer(), primary_key=True)
    license_number = db.Column(db.String(50))
    specialization = db.Column(db.String(100))
    organization = db.Column(db.String(100))
    
    #? DOCTOR TO ASSESSMENT
    doctor_assessment = db.relationship('PatientAssessment',backref='doctor_assessment',lazy=True)
    
    #! DOCTOR TO USER
    doctor_user = db.Column(db.Integer,db.ForeignKey('user.id'),nullable=False)

    def __repr__(self):
        return f"User('{self.license_number}', '{self.specialization}', '{self.organization}')"

    

class Patient(db.Model):
    __tablename__ = 'patient'  # Specify the table name
        
    id = db.Column(db.Integer(), primary_key=True,nullable=False)
    medical_id = db.Column(db.String(20)) 
    medical_history = db.Column(db.String(1000),nullable=False)
    age = db.Column(db.String(10),nullable=False)
    marital_status = db.Column(db.String(100))
    educational_attainment = db.Column(db.String(100))
    family_history_illnesses = db.Column(db.String(200),nullable=False)
    
    #? PATIENT TO ASSESSMENT
    patient_assessments = db.relationship('PatientAssessment',backref='patient_assessments',lazy=True)
    
    #! PATIENT TO USER
    patient_user = db.Column(db.Integer,db.ForeignKey('user.id'),nullable=False)


    
    
class PatientAssessment(db.Model):
    __tablename__ = 'patient_assessment'  # Specify the table name
        
    id = db.Column(db.Integer(), primary_key=True)
    chief_complaint = db.Column(db.String(1000),nullable=False)
    medical_diagnosis = db.Column(db.String(1000),nullable=False)
    height_ft  = db.Column(db.String(10))
    weight_lbs = db.Column(db.String(10))
    allergies = db.Column(db.String(100))
    past_medical_history = db.Column(db.String(1000),nullable=False)
   
    
    #? PATIENT ASSESSMENT TO VITAL SIGNS
    assessment_vital_signs = db.relationship('VitalSigns',backref='assessment_vital_signs',lazy=True)
    
    #? PATIENT ASSESSMENT TO REVIEW OF SYSTEMS
    assessment_review_of_systems = db.relationship('ReviewOfSystems',backref='review_of_systems',lazy=True)
    
    
    #! PATIENT ASSESSMENT TO USER
    assessment_patient = db.Column(db.Integer,db.ForeignKey('user.id'),nullable=False)
    #! PATIENT ASSESSMENT TO PATIENT
    assessment_patient = db.Column(db.Integer,db.ForeignKey('patient.id'),nullable=False)
    # !NURSE THAT ADMINISTER ASSESSMENT TO PATIENT
    registered_nurse = db.Column(db.Integer,db.ForeignKey('doctor.id'),nullable=False)


    
    
class VitalSigns(db.Model):
    __tablename__ = 'vital_signs'  # Specify the table name
    
    id = db.Column(db.Integer(), primary_key=True,nullable=False)
    temperature_c = db.Column(db.String(30))
    bp_mmHg = db.Column(db.String(30))
    pulse_rate_bpm = db.Column(db.String(30))
    respiratory_rate_bpm = db.Column(db.String(30))
    
    
    #! VITAL SIGNS TO PATIENT ASSESSMENT
    assessment_vital = db.Column(db.Integer,db.ForeignKey('patient_assessment.id'),nullable=False)
   
    
    
class ReviewOfSystems(db.Model):
    __tablename__ = 'review_of_systems'  # Specify the table name
    
    id = db.Column(db.Integer(), primary_key=True,nullable=False)
    sensory = db.Column(db.String(30))
    musculoskeletal = db.Column(db.String(30))
    integumentary = db.Column(db.String(30))
    neurovascular = db.Column(db.String(30))
    circulatory = db.Column(db.String(30))
    respiratory = db.Column(db.String(30))
    dental = db.Column(db.String(30))
    psychosocial = db.Column(db.String(30))
    nutrition = db.Column(db.String(30))
    elimination =  db.Column(db.String(30))
    
    #! REVIEW OF SYSTEMS TO PATIENT ASSESSMENT
    assessment_review = db.Column(db.Integer,db.ForeignKey('patient_assessment.id'),nullable=True)