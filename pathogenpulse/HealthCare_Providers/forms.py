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

def get_Employee():
    #? GET ALL THE CURRENT USER
    userInfo =  User.query.filter_by(id=current_user.id).first()
    
    #? FIND SPECIFIC ORGANIZATION USER IS ATTACHED TO
    organization = userInfo.providers_user
    all_employees = User.query.filter_by(user_organization=organization.id).all() 
    # Concatenate the full name
    for employee in all_employees:
        employee.full_name = f"{employee.first_name} {employee.middle_name} {employee.last_name}"
    
    return all_employees



class createAccount(FlaskForm):
    GENDER = [('','Choose...'),('1','Male'),('2','Female')]
    EMPLOYEE_TYPE = [('','Choose...'),('1','Medical Doctor'),('2','Registered Nurse'),('3','Nurse Assistant'),('4','Laboratory Technician')]
    
    first_name = StringField('First Name ',validators=[DataRequired(),Length(min=1,max=100)])
    middle_name = StringField('Middle Name ',validators=[DataRequired(),Length(min=1,max=100)])
    last_name = StringField('Last Name ',validators=[DataRequired(),Length(min=1,max=100)])
    profile = FileField('Photo',validators=[FileAllowed(['jpg', 'png','jpeg','gif'])])
    date_of_birth = DateField(u'Date of Birth')
    gender = SelectField(u'Gender',choices=GENDER)
    email_address = StringField('Email Address',validators=[DataRequired()])
    employee_type = SelectField(u'Account Type',choices=EMPLOYEE_TYPE)
    city_town = StringField('City',validators=[DataRequired()])
    
    address_one = TextAreaField('Address 1 ',validators=[DataRequired()])
    address_two = TextAreaField('Address 2 ')
    phone_number_one = StringField('Mobile',validators=[DataRequired(),Length(min=5,max=20)])
    phone_number_two = StringField('Telephone')
    submit = SubmitField('Create Account')
    
class PasswordReset(FlaskForm):
    employee = QuerySelectField('Employee',query_factory=get_Employee, get_label='full_name',allow_blank=False)
    
    password = PasswordField('Password',validators=[DataRequired()])
    confirm_password = PasswordField('Confirm Password',validators=[DataRequired(),EqualTo('password')])

    
    submit = SubmitField('Reset Password')