from wtforms import validators
from pathogenpulse import db,current_user,current_app, bcrypt
from flask_wtf import FlaskForm
from wtforms import StringField,PasswordField,BooleanField,SubmitField,IntegerField,SelectField, DateField,StringField,DateTimeField, TimeField,TextAreaField, SelectMultipleField,RadioField, widgets
from flask_wtf.file import FileField, FileAllowed, FileRequired
from wtforms.validators import DataRequired,Length,Email,EqualTo,ValidationError,InputRequired,url
# from flask_security.forms import LoginForm
from wtforms.fields.html5 import DateField, TimeField,URLField
from wtforms_sqlalchemy.fields import QuerySelectField
from pathogenpulse.models import User,Role, Address
from flask_security.forms import LoginForm
# from wtforms.widgets import CheckboxInput

# from wtforms_components import 

class MultipleCheckboxField(SelectMultipleField):
    widget = widgets.ListWidget(prefix_label=False)
    option_widget = widgets.CheckboxInput()

class loginForm(FlaskForm):
    email = StringField('Email ',validators=[DataRequired(),Length(min=6,max=100)])
    password = PasswordField('Password ',validators=[DataRequired(),Length(min=2,max=30)])
    remember = BooleanField('Remember')
    submit = SubmitField('Login')
    

    
class register(FlaskForm):
    GENDER = [('','Choose...'),('1','Male'),('2','Female')]
    ACCOUNT_TYPE = [('','Choose...'),('1','Government Hospital'),('2','Private Hospital'),('3','Clinic'),('4','Government Agency'),('5','Non-Governmental Organization')]
    # USER_ACCOUNT_TYPE = [('1','Private Hospital/Clinic'),('2','Public Hospital/Clinic')] / ('1','Doctor'),('2','Nurse'),('3','Laboratory Technician')
    COUNTRY = [('','Choose...'),('1','Liberia'),('2','Sierra Leon'),('3','Ivory Cost'),('4','Guinea')]
    COUNTY = [('','Choose...'),('1','Monsterrado'),('2','Margibi'),('3','Bong'),('4','Nimba'),('5','Grand Bassa'),('6','Lofa'),('7','Grand Capemount'),('8','Bomi'),('9','Grand Kru'),('10','Maryland'),('11','Grand Gedeh'),('12','Sinoe'),('13','River Cess'),('14','River Gee'),('15','Borpolu')]
    INSURANCE = [('','Choose...'),('1','Hospital/Clinic Insured'),('2','Not Insured')]
    
    SPECIALTIES = [('Allergy and Immunology','Allergy and Immunology'),('Anesthesiology','Anesthesiology'),('Cardiology','Cardiology'),('Dermatology','Dermatology'),('Emmergency Medicine','Emmergency Medicine'),('Endocrinology','Endocrinology'),('Family Medicine','Family Medicine'),('Gastroentrology','Gastroentrology'),('General Surgery','General Surgery'),('Hematology','Hematology'),('Infectious Disease','Infectious Disease'),('Internal Medicine','Internal Medicine'),('Nephrology','Nephrology'),('Neurology','Neurology'),('Obstetrics and Gynecology','Obstetrics and Gynecology'),('Ophthalmology','Ophthalmology'),('Orthopedic Surgery','Orthopedic Surgery'),('Otolaryngology (ENT)','Otolaryngology (ENT)'),('Pediatric_Medicine','Pediatric Medicine'),('Physical Medicine and Rehabilitation','Physical Medicine and Rehabilita..'),('Plastic Surgery','Plastic Surgery'),('Psychiatry','Psychiatry'),('Pulmonology','Pulmonology'),('Radiology','Radiology'),('Rheumatology','Rheumatology'),('Urology','Urology')]
    OWNERSHIP = [('','Choose...'),('1','Public Hospital/Clinic'),('2','Privately owned')]
    
    organization_name = StringField('Hospital/Clinic/Organization',validators=[DataRequired()])
    hospital_id =  StringField('Generated ID',validators=[DataRequired()])
    number_of_beds =  StringField('Number of Beds',validators=[DataRequired(),Length(min=1,max=100)])
    number_of_staff =  StringField('Number of Staffs',validators=[DataRequired(),Length(min=1,max=100)])
    specialties =  MultipleCheckboxField('Medical specialties equipped to handle)',choices=SPECIALTIES)
    insurance_accepted = SelectField(u'Insurance',choices=INSURANCE)
    accreditation =  StringField('Accreditation',validators=[DataRequired()])
    ownership =  SelectField(u'Ownership',choices=OWNERSHIP)            
                         
    
    first_name = StringField('First Name ',validators=[DataRequired(),Length(min=1,max=100)])
    middle_name = StringField('Middle Name ',validators=[DataRequired(),Length(min=1,max=100)])
    last_name = StringField('Last Name ',validators=[DataRequired(),Length(min=1,max=100)])
    date_of_birth = DateField(u'Date of Birth')
    gender = SelectField(u'Gender',choices=GENDER)
    email_address = StringField('Email Address',validators=[DataRequired()])
    user_type = SelectField(u'Account Type',choices=ACCOUNT_TYPE)
    country = SelectField(u'Country',choices=COUNTRY)
    county = SelectField(u'County',choices=COUNTY)
    city_town = StringField('City',validators=[DataRequired()])
    
    address_one = TextAreaField('Address 1 ',validators=[DataRequired()])
    address_two = TextAreaField('Address 2 ')
    phone_number_one = StringField('Mobile 1 ',validators=[DataRequired(),Length(min=5,max=20)])
    phone_number_two = StringField('Mobile 2 ')
    password = PasswordField('Password',validators=[DataRequired()])
    confirm_password = PasswordField('Confirm Password',validators=[DataRequired(),EqualTo('password')])
    
    submit = SubmitField('Create Account')
    
    
    #? CHECK DATABASE FOR DUPLICATE OF PHONE NUMBER ONE (1)
    def validate_phone_number_one(self,phone_number_one): 
        is_phone_number = Address.query.filter_by(phone_number_one=phone_number_one.data).first()
        if is_phone_number:
            raise ValidationError('This phone number belongs to someone else',phone_number_one.data)
        else:
            print('Phone number  does not belongs to someone....',phone_number_one.data)
            pass
        
    #? CHECK DATABASE FOR DUPLICATE OF PHONE NUMBER TWO (2)
    def validate_phone_number_two(self,phone_number_two):
        is_phone_number = Address.query.filter_by(phone_number_two=phone_number_two.data).first()
        if is_phone_number:
            raise ValidationError('This phone number belongs to someone else',phone_number_two.data)
        else:
            print('Phone number  does not belongs to someone....',phone_number_two.data)
            pass
        
        
    #? CHECK DATABASE FOR DUPLICATE OF EMAIL ADDRESS 
    def validate_email_address(self,email_address):
        is_email_address = User.query.filter_by(email=email_address.data).first()
        if is_email_address:
            raise ValidationError('This email address belongs to someone else',email_address.data)
        else:
            print('email address  does not belongs to someone....',email_address.data)
    
    
    
class UpdateRegistration(FlaskForm):
    GENDER = [('','Choose...'),('1','Male'),('2','Female')]
    ACCOUNT_TYPE = [('','Choose...'),('1','Government Hospital'),('2','Private Hospital'),('3','Clinic'),('4','Government Agency'),('5','Non-Governmental Organization')]
    # USER_ACCOUNT_TYPE = [('1','Private Hospital/Clinic'),('2','Public Hospital/Clinic')] / ('1','Doctor'),('2','Nurse'),('3','Laboratory Technician')
    COUNTRY = [('','Choose...'),('1','Liberia'),('2','Sierra Leon'),('3','Ivory Cost'),('4','Guinea')]
    COUNTY = [('','Choose...'),('1','Monsterrado'),('2','Margibi'),('3','Bong'),('4','Nimba'),('5','Grand Bassa'),('6','Lofa'),('7','Grand Capemount'),('8','Bomi'),('9','Grand Kru'),('10','Maryland'),('11','Grand Gedeh'),('12','Sinoe'),('13','River Cess'),('14','River Gee'),('15','Borpolu')]
    INSURANCE = [('','Choose...'),('1','Hospital/Clinic Insured'),('2','Not Insured')]
    
    SPECIALTIES = [('Allergy and Immunology','Allergy and Immunology'),('Anesthesiology','Anesthesiology'),('Cardiology','Cardiology'),('Dermatology','Dermatology'),('Emmergency Medicine','Emmergency Medicine'),('Endocrinology','Endocrinology'),('Family Medicine','Family Medicine'),('Gastroentrology','Gastroentrology'),('General Surgery','General Surgery'),('Hematology','Hematology'),('Infectious Disease','Infectious Disease'),('Internal Medicine','Internal Medicine'),('Nephrology','Nephrology'),('Neurology','Neurology'),('Obstetrics and Gynecology','Obstetrics and Gynecology'),('Ophthalmology','Ophthalmology'),('Orthopedic Surgery','Orthopedic Surgery'),('Otolaryngology (ENT)','Otolaryngology (ENT)'),('Pediatric_Medicine','Pediatric Medicine'),('Physical Medicine and Rehabilitation','Physical Medicine and Rehabilita..'),('Plastic Surgery','Plastic Surgery'),('Psychiatry','Psychiatry'),('Pulmonology','Pulmonology'),('Radiology','Radiology'),('Rheumatology','Rheumatology'),('Urology','Urology')]
    OWNERSHIP = [('','Choose...'),('1','Public Hospital/Clinic'),('2','Privately owned')]
    
    organization_name = StringField('Organization',validators=[DataRequired()])
    hospital_id =  StringField('Generated ID',validators=[DataRequired()])
    number_of_beds =  StringField('Number of Beds',validators=[DataRequired(),Length(min=1,max=100)])
    number_of_staff =  StringField('Number of Staffs',validators=[DataRequired(),Length(min=1,max=100)])
    specialties =  MultipleCheckboxField('Medical specialties equipped to handle)',choices=SPECIALTIES)
    insurance_accepted = SelectField(u'Insurance',choices=INSURANCE)
    accreditation =  StringField('Accreditation',validators=[DataRequired()])
    ownership =  SelectField(u'Ownership',choices=OWNERSHIP)            
                         
    
    first_name = StringField('First Name ',validators=[DataRequired(),Length(min=1,max=100)])
    middle_name = StringField('Middle Name ',validators=[DataRequired(),Length(min=1,max=100)])
    last_name = StringField('Last Name ',validators=[DataRequired(),Length(min=1,max=100)])
    date_of_birth = DateField(u'Date of Birth')
    gender = SelectField(u'Gender',choices=GENDER)
    email_address = StringField('Email Address',validators=[DataRequired()])
    user_type = SelectField(u'Account Type',choices=ACCOUNT_TYPE)
    country = SelectField(u'Country',choices=COUNTRY)
    county = SelectField(u'County',choices=COUNTY)
    city_town = StringField('City',validators=[DataRequired()])
    
    address_one = TextAreaField('Address 1 ',validators=[DataRequired()])
    address_two = TextAreaField('Address 2 ')
    phone_number_one = StringField('Telephone 1 ',validators=[DataRequired(),Length(min=5,max=20)])
    phone_number_two = StringField('Telephone 2 ')
    password = PasswordField('Password',validators=[DataRequired()])
    confirm_password = PasswordField('Confirm Password',validators=[DataRequired(),EqualTo('password')])
    
    facebook = StringField('Facebook')
    twitter = StringField('Twitter')
    linkedin = StringField('Linkedin')
    instagram = StringField('Instagram')
    
    submit = SubmitField('Create Account')
    
    
    #? CHECK DATABASE FOR DUPLICATE OF PHONE NUMBER ONE (1)
    def validate_phone_number_one(self,phone_number_one): 
        is_phone_number = Address.query.filter_by(phone_number_one=phone_number_one.data).first()
        if is_phone_number:
            raise ValidationError('This phone number belongs to someone else',phone_number_one.data)
        else:
            print('Phone number  does not belongs to someone....',phone_number_one.data)
            pass
        
    #? CHECK DATABASE FOR DUPLICATE OF PHONE NUMBER TWO (2)
    def validate_phone_number_two(self,phone_number_two):
        is_phone_number = Address.query.filter_by(phone_number_two=phone_number_two.data).first()
        if is_phone_number:
            raise ValidationError('This phone number belongs to someone else',phone_number_two.data)
        else:
            print('Phone number  does not belongs to someone....',phone_number_two.data)
            pass
        
        
    #? CHECK DATABASE FOR DUPLICATE OF EMAIL ADDRESS 
    def validate_email_address(self,email_address):
        is_email_address = User.query.filter_by(email=email_address.data).first()
        if is_email_address:
            raise ValidationError('This email address belongs to someone else',email_address.data)
        else:
            print('email address  does not belongs to someone....',email_address.data)
        


class updatePassword(FlaskForm):
    userID = StringField('Account ID')
    old_password = PasswordField('Old Password',validators=[DataRequired()])
    new_password = PasswordField('New Password',validators=[DataRequired()])
    confirm_new_password = PasswordField('Confirm New Password',validators=[DataRequired(),EqualTo('new_password',message='Confirm password not match new password')])
    
    submit = SubmitField('Update Password')
    
    
    def validate_old_password(self,old_password):
        user = User.query.filter_by(id=current_user.id).first()
        is_password = bcrypt.check_password_hash(user.password,old_password.data)
        if is_password:
            pass
        else:
            raise ValidationError('password not associated with your account')
            # print('Password Associated with user.... 2',old_password.data)

