from pathogenpulse import db, bcrypt, current_app,user_datastore,security,app
from flask import Blueprint, render_template, redirect, url_for, current_app,request, Response,send_file,make_response, send_from_directory,session
from flask_security import datastore, login_required, current_user,roles_required, login_user, utils,roles_accepted,logout_user
from pathogenpulse.models import User,Role, Address
from ..HealthCare_Providers.models import Organization
from ..HealthCare_Providers.forms import createAccount,PasswordReset
from ..Users.forms import UpdateRegistration
from ..Users.utils import userIdString,save_profile

from datetime import date



providers = Blueprint('providers',__name__)


" HEALTH CARE PROVIDERS ADMIN DASHBOARD"
# @providers.route('/provider/administrative/dashboard',methods=['GET','POST'])
# @login_required
# @roles_accepted('admin')
# def provider_healthcare_dashboard():
#     organization = Organization.query.filter_by(id=current_user.user_organization).first()
    
    
#     heading_two = 'Admin'
#     heading_one = None
#     if organization:
#         heading_one = organization.organization_name
#     else:
#         heading_one = "Healthcare Provider"
#     return render_template('provider/provider_healthcare_providers_dashboard.html',title='Dashboard',heading_one=heading_one,heading_two=heading_two)


"PROVIDER USER PROFILE "

@providers.route('/providers/administrator/user/profile',methods=['GET','POST'])
@login_required
@roles_accepted('admin')
def provider_my_profile():
    UpdateRegistrationForm = UpdateRegistration()
    # if current_user.is_authenticated:
    #     pass
    # else:
    #     return redirect(url_for('authentication.logout'))
    
    #? SETTING FORM DEFAULT VALUES
    UpdateRegistrationForm.organization_name.data = current_user.providers_user.organization_name
    UpdateRegistrationForm.facebook.data = current_user.providers_user.providers_address[0].facebook
    UpdateRegistrationForm.twitter.data = current_user.providers_user.providers_address[0].twitter
    UpdateRegistrationForm.linkedin.data = current_user.providers_user.providers_address[0].linkedin
    UpdateRegistrationForm.instagram.data = current_user.providers_user.providers_address[0].instagram
    
    UpdateRegistrationForm.first_name.data = current_user.first_name
    UpdateRegistrationForm.middle_name.data = current_user.middle_name
    UpdateRegistrationForm.last_name.data = current_user.last_name
    UpdateRegistrationForm.date_of_birth.data = current_user.date_of_birth
    UpdateRegistrationForm.gender.data = current_user.gender
    UpdateRegistrationForm.email_address.data = current_user.providers_user.providers_address[0].email_address
    UpdateRegistrationForm.user_type.data = current_user.user_type
    UpdateRegistrationForm.country.data = current_user.providers_user.providers_address[0].country
    UpdateRegistrationForm.county.data = current_user.providers_user.providers_address[0].county
    UpdateRegistrationForm.city_town.data = current_user.providers_user.providers_address[0].city_town
    UpdateRegistrationForm.address_one.data = current_user.providers_user.providers_address[0].address_one
    UpdateRegistrationForm.address_two.data = current_user.providers_user.providers_address[0].address_two
    UpdateRegistrationForm.phone_number_one.data = current_user.providers_user.providers_address[0].phone_number_one
    UpdateRegistrationForm.phone_number_two.data = current_user.providers_user.providers_address[0].phone_number_two
    
    return render_template('provider/provider_my_profile.html',title='Providers',UpdateRegistrationForm=UpdateRegistrationForm)


"PROVIDER USER EDIT ACCOUNT DETAILS "
@providers.route('/providers/administrator/edit/account',methods=['GET','POST'])
@login_required
@roles_accepted('admin')
def provider_edit_account():
  
    return render_template('provider/provider_edit_account.html',title='Providers')

"PROVIDER USER PASSWORD RESET "
@providers.route('/providers/administrator/password/reset',methods=['GET','POST'])
@login_required
@roles_accepted('admin')
def provider_password_reset():
  
    return render_template('provider/provider_password_reset.html',title='Providers')


"PROVIDER REGISTER USER ACCOUNT"
@providers.route('/providers/administrator/register/account',methods=['GET','POST'])
@login_required
@roles_accepted('admin')
def provider_register_account():
    createAccountForm = createAccount()
    
    if createAccountForm.validate_on_submit():
        organization = Organization.query.filter_by(id=current_user.user_organization).first()
            
        first_name = createAccountForm.first_name.data
        middle_name = createAccountForm.middle_name.data
        last_name = createAccountForm.last_name.data
        date_of_birth = createAccountForm.date_of_birth.data
        email_address = createAccountForm.email_address.data
        country = organization.providers_address[0].country
        county = organization.providers_address[0].county
        city_town = createAccountForm.city_town.data
        address_one = createAccountForm.address_one.data
        address_two = createAccountForm.address_two.data
        phone_number_one = createAccountForm.phone_number_one.data
        phone_number_two = createAccountForm.phone_number_two.data
        assigned_role = None
        user_id = userIdString()
        
        profile = save_profile(createAccountForm.profile.data,None)
        if profile:
            pass
        else:
            profile = "default-profile.jpg"
            
        gender = None

        
        if  createAccountForm.employee_type.data == '1':
            employee_type = 'Medical Doctor'
            assigned_role = 'Doctor'
        elif  createAccountForm.employee_type.data == '2':
            employee_type = 'Registered Nurse'
            assigned_role = 'Nurse'
        elif  createAccountForm.employee_type.data == '3':
            employee_type = 'Nurse Assistant'
            assigned_role = 'Nurse_Assistant'
        elif  createAccountForm.employee_type.data == '4':
            employee_type = 'Laboratory Technician'
            assigned_role = 'Laboratory_Technician'

            
            
        if createAccountForm.gender.data == '1':
            gender = 'Male'
        elif createAccountForm.gender.data == '2':
            gender = 'Female'
            
        default_password = 'pathogenpulse@Forever231'
        #? SETTING PASSWORD HASH USING UTF-8 ENCODING
        hashed_password = bcrypt.generate_password_hash(default_password).decode('utf-8')
        
    
        #? ADD ORGANIZATION ADDRESS HERE
        address = Address(country=country,county=county,city_town=city_town,address_one=address_one,address_two=address_two,email_address=email_address,phone_number_one=phone_number_one,phone_number_two=phone_number_two,emergency_contact='None',website='None',address_provider=organization.id)
        db.session.add(address)
        
        #? ADDING NEW USER TO USER DATA STORE
        adduser = user_datastore.create_user(user_id=user_id,email=email_address,password=hashed_password,first_name=first_name,middle_name=middle_name,last_name=last_name,gender=gender,date_of_birth=date_of_birth,user_type=employee_type,profile_picture=profile,user_organization=organization.id)
        db.session.add(adduser)
        db.session.commit()
        
        #? ADDING NEW USER TO USER DATA STORE
        add_new_role = user_datastore.find_or_create_role(assigned_role)
        user_datastore.add_role_to_user(adduser, add_new_role)
        db.session.commit()

        # flash(f'User account created successfully with default password: {default_password}','success')
        print(f'User account created successfully with default password: {default_password}')
        return redirect(url_for('providers.provider_register_account'))
        
    return render_template('provider/provider_register_account.html',title='Providers',createAccountForm=createAccountForm)

"PROVIDER FIND AND RESET USER PASSWORD   "
@providers.route('/providers/administrator/account/password/reset',methods=['GET','POST'])
@login_required
@roles_accepted('admin')
def provider_reset_user_password():
    PasswordResetForm = PasswordReset()

    
    organization = Organization.query.filter_by(id=current_user.user_organization).first()
    
    if PasswordResetForm.validate_on_submit():
        user_obj = PasswordResetForm.employee.raw_data
        password = PasswordResetForm.confirm_password.data
        
       
        
        user = User.query.get(user_obj)
        print('>>>> USER Object :',user_obj)
        
        # GENERATE PASSWORD HASH
        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
            
        
        user.password = hashed_password
        db.session.commit()
        
        # flash('Password has been successfully updated...','success')
        return redirect(url_for('providers.provider_reset_user_password'))    
    else:
        print('Validation Check Failed....')
        
        
        
    heading_two = 'Administrator'
    heading_three = 'Password Reset'
    heading_one = None
    if organization:
        heading_one = organization.organization_name
    else:
        heading_one = "Microvision Liberia"
        
    return render_template('provider/provider_reset_user_password.html',title='Providers',PasswordResetForm=PasswordResetForm)


" HEALTH CARE PROVIDERS HOSPITALS"
@providers.route('/provider/administrator/hospitals',methods=['GET','POST'])
@login_required
@roles_accepted('admin')
def provider_healthcare_providers_hospitals():
    
    
    organization = Organization.query.filter_by(id=current_user.user_organization).first()
    
    heading_two = 'Hospital'
    heading_one = None
    if organization:
        heading_one = organization.organization_name
    else:
        heading_one = "Microvision Liberia"
  
    return render_template('provider/provider_healthcare_providers_hospitals.html',title='Providers')


" HEALTH CARE PROVIDERS CLINICS"
@providers.route('/provider/administrator/clinics',methods=['GET','POST'])
@login_required
@roles_accepted('admin')
def provider_healthcare_providers_clinics():
    
    
    organization = Organization.query.filter_by(id=current_user.user_organization).first()
    
    heading_two = 'Clinic'
    heading_one = None
    if organization:
        heading_one = organization.organization_name
    else:
        heading_one = "Microvision Liberia"
        
    return render_template('provider/provider_healthcare_providers_clinics.html',title='Providers')



" HEALTH CARE PROVIDERS VIEW ALL EMPLOYEE"
@providers.route('/provider/administrator/view/employees',methods=['GET','POST'])
@login_required
@roles_accepted('admin')
def provider_healthcare_view_employee():
    
    
    organization = Organization.query.filter_by(id=current_user.user_organization).first()
    # GET ALL REGISTERED EMPLOYEE
    all_registered = User.query.filter_by(user_organization=organization.id).all()
    
    date_today = date.today() 
    current_year = date_today.strftime('%Y')
    
    heading_two = 'Administrator'
    heading_three = 'Employees'
    heading_one = None
    if organization:
        heading_one = organization.organization_name
    else:
        heading_one = "Microvision Liberia"
        
    return render_template('provider/provider_healthcare_view_employee.html',title='All Employees',heading_two=heading_two,heading_three=heading_three,heading_one=heading_one,all_registered=all_registered,current_year=current_year,date=date)



" HEALTH CARE PROVIDERS VIEW EMPLOYEE"
@providers.route('/provider/administrator/view/employee',methods=['GET','POST'])
@login_required
@roles_accepted('admin')
def healthcare_providers_view_employee():
    
    
    organization = Organization.query.filter_by(id=current_user.user_organization).first()
    
    heading_two = 'Hospital'
    heading_one = None
    if organization:
        heading_one = organization.organization_name
    else:
        heading_one = "Microvision Liberia"
  
    return render_template('provider/healthcare_providers_view_employee.html',title='Providers')


" HEALTH CARE PROVIDERS EDIT EMPLOYEE"
@providers.route('/provider/administrator/edit/employee',methods=['GET','POST'])
@login_required
@roles_accepted('admin')
def healthcare_providers_edit_employee():
    
    
    organization = Organization.query.filter_by(id=current_user.user_organization).first()
    
    heading_two = 'Hospital'
    heading_one = None
    if organization:
        heading_one = organization.organization_name
    else:
        heading_one = "Microvision Liberia"
  
    return render_template('provider/healthcare_providers_edit_employee.html',title='Providers')


" HEALTH CARE PROVIDERS DELETE EMPLOYEE"
@providers.route('/provider/administrator/delete/employee',methods=['GET','POST'])
@login_required
@roles_accepted('admin')
def healthcare_providers_delete_employee():
    
    
    organization = Organization.query.filter_by(id=current_user.user_organization).first()
    
    heading_two = 'Employee'
    heading_one = None
    if organization:
        heading_one = organization.organization_name
    else:
        heading_one = "Microvision Liberia"
  
    return render_template('provider/healthcare_providers_delete_employee.html',title='Providers')
