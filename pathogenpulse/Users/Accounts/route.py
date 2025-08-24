from pathogenpulse import db, bcrypt, current_app,user_datastore,security,app
from flask import Blueprint, render_template, redirect, url_for, current_app,request, Response,send_file,make_response, send_from_directory,session
from flask_security import datastore, login_required, current_user,roles_required, login_user, utils,roles_accepted,logout_user
from flask.helpers import flash
from ...Users.utils import userIdString, studentQRCodeString, userIDGenerator

from pathogenpulse.models import User,Role, Address,Organization


from ..forms import register

accounts = Blueprint('accounts',__name__)

#? REDIRECT USERS TO THEIR DASHBOARDS BASED ON THEIR ACCOUNT TYPES (ROLES)
@login_required
@accounts.route('/redirecting/dashboard',methods=['GET','POST'])
def dashboard_switch():
    
    if current_user.is_authenticated:
        if current_user.has_role('superuser'):
            return redirect(url_for('administrator.super_admin_dashboard'))
        elif  current_user.has_role('admin'):
            return redirect(url_for('accounts.provider_healthcare_dashboard'))
        elif current_user.has_role('Doctor'):
            return redirect(url_for('accounts.provider_healthcare_employees_dashboard'))
        elif current_user.has_role('Nurse'):
            return redirect(url_for('accounts.provider_healthcare_employees_dashboard'))
        elif current_user.has_role('patient'):
            return redirect(url_for('accounts.patient_dashboard'))
        elif current_user.has_role('ngo'):
            return redirect(url_for('accounts.ngo_dashboard'))
        else:
            print('No Role associated with this user')
    else:
        print('Current user is not login')
    # flash('This account is not associated with a role')
    return redirect(url_for('authentication.login_page'))


#?""" REGISTRATION PAGE FOR NEW ACCOUNTS"""
@accounts.route('/create/new/account',methods=['GET','POST'])
def registration():
    prev_route = request.referrer

    registerForm = register()
    
    generated_hospital_id = studentQRCodeString()
    registerForm.hospital_id.data = generated_hospital_id
    

    if registerForm.validate_on_submit():
        print('This form is valid')
        
        first_name = registerForm.first_name.data
        middle_name = registerForm.middle_name.data
        last_name = registerForm.last_name.data
        date_of_birth = registerForm.date_of_birth.data
        email_address = registerForm.email_address.data
        country = None
        county = None
        city_town = registerForm.city_town.data
        address_one = registerForm.address_one.data
        address_two = registerForm.address_two.data
        phone_number_one = registerForm.phone_number_one.data
        phone_number_two = registerForm.phone_number_two.data
        password = registerForm.password.data
        confirm_password = registerForm.confirm_password.data
        assigned_role = None
        user_id = userIdString()
        
        # COUNTRY
        if registerForm.country.data == '1':
            country = 'Liberia'
        elif registerForm.country.data == '2':
            country = 'Sierra Leone'
        elif registerForm.country.data == '3':
            country = 'Guinea'
        elif registerForm.country.data == '4':
            country = 'Ivory Coast'
        
        # COUNTY
        if registerForm.county.data == '1':
            county = 'Monsterrado'
        elif registerForm.county.data == '2':
            county = 'Margibi'
        elif registerForm.county.data == '3':
            county = 'Bong'
        elif registerForm.county.data == '4':
            county = 'Nimba'
        elif registerForm.county.data == '5':
            county = 'Grand Bassa'
        elif registerForm.county.data == '6':
            county = 'Lofa'
        elif registerForm.county.data == '7':
            county = 'Grand Capemount'
        elif registerForm.county.data == '8':
            county = 'Bomi'
        elif registerForm.county.data == '9':
            county = 'Grand Kru'
        elif registerForm.county.data == '10':
            county = 'Maryland'
        elif registerForm.county.data == '11':
            county = 'Grand Gedeh'
        elif registerForm.county.data == '12':
            county = 'Sinoe'
        elif registerForm.county.data == '13':
            county = 'River Cess'
        elif registerForm.county.data == '14':
            county = 'River Gee'
        elif registerForm.county.data == '15':
            county = 'Borpolu'
        
        # ORGANIZATION
        organization_name = registerForm.organization_name.data
        hospital_id = registerForm.hospital_id.data
        number_of_beds = registerForm.number_of_beds.data
        number_of_staff =  registerForm.number_of_staff.data
        get_insurance = None
        accreditation = registerForm.accreditation.data
        ownership = None
        gender = None
        specialties = []
        
        if registerForm.ownership.data == '1':
            ownership = 'Public Hospital'
        elif registerForm.ownership.data == '2':
            ownership = 'Private Hospital'
        elif registerForm.ownership.data == '3':
            ownership = 'Clinic'
        elif registerForm.ownership.data == '4':
            ownership = 'Government Agency'
        elif registerForm.ownership.data == '5':
            ownership = 'Non-Governmental Organization'

        
        if registerForm.insurance_accepted.data == '1':
            get_insurance = True
        elif registerForm.insurance_accepted.data == '2':
            get_insurance = False
        
        
        if  registerForm.user_type.data == '1':
            user_type = 'public_hospital'
            assigned_role = 'admin'
        elif  registerForm.user_type.data == '2':
            user_type = 'private_hospital'
            assigned_role = 'admin'
        elif  registerForm.user_type.data == '3':
            user_type = 'clinic'
            assigned_role = 'admin'
        elif  registerForm.user_type.data == '4':
            user_type = 'government'
            assigned_role = 'gov'
        elif  registerForm.user_type.data == '5':
            user_type = 'non_governmental_org'
            assigned_role = 'ngo'
            
            
        if registerForm.gender.data == '1':
            gender = 'Male'
        elif registerForm.gender.data == '2':
            gender = 'Female'
            
        specialties =  ','.join(registerForm.specialties.data)

            
        print(f'specialties: {list(specialties)}')
        
 
        #? SETTING PASSWORD HASH USING UTF-8 ENCODING
        hashed_password = bcrypt.generate_password_hash(confirm_password).decode('utf-8')
        
                
        #? CREATING THE ORGANIZATION HERE
        add_entity = Organization(organization_name=organization_name,hospital_id=hospital_id,number_of_beds=number_of_beds,number_of_staff=number_of_staff,doctors=0,nurses=0,specialties=specialties,insurance_accepted=get_insurance,accreditation=accreditation,ownership=ownership,satisfaction_rating=0)
        db.session.add(add_entity)
        db.session.commit()
    
        
        #? ADD ORGANIZATION ADDRESS HERE
        addr_two = Address(country=country,county=county,city_town=city_town,address_one=address_one,address_two=address_two,email_address=email_address,phone_number_one=phone_number_one,phone_number_two=phone_number_two,emergency_contact='None',website='None',address_provider=add_entity.id)
        db.session.add(addr_two)
        
        #? ADDING NEW USER TO USER DATA STORE
        adduser = user_datastore.create_user(user_id=user_id,email=email_address,password=hashed_password,first_name=first_name,middle_name=middle_name,last_name=last_name,gender=gender,date_of_birth=date_of_birth,user_type=user_type,profile_picture="default-profile.jpg",user_organization=add_entity.id)
        db.session.add(adduser)
        db.session.commit()
        
        #? ADDING NEW USER TO USER DATA STORE
        add_new_role = user_datastore.find_or_create_role(assigned_role)
        user_datastore.add_role_to_user(adduser, add_new_role)
        db.session.commit()

        
        flash('Account created successfully, please login and continue adding details','success')
        print("Account created successfully, please login and continue adding details")
        return redirect(url_for('authentication.login_page'))
        
    return render_template('registration.html',title="Registration",registerForm=registerForm)




# ? HEALTH CARE PROVIDERS MEDICAL DOCTORS, NURSE, NURSE ASSISTANT, LAB TECHNICIAN, ETC. DASHBOARD 
@accounts.route('/provider/account/user/dashboard',methods=['GET','POST'])
@login_required
@roles_accepted('Doctor','Nurse','Nurse_Assistant','Laboratory_Technician')
def provider_healthcare_employees_dashboard():
    organization = Organization.query.filter_by(id=current_user.user_organization).first()
    
    
    heading_two = current_user.user_type
    heading_one = None
    if organization:
        heading_one = organization.organization_name
    else:
        heading_one = "Healthcare Provider"
    return render_template('doctor/doctor_healthcare_employees_dashboard.html',title='Dashboard',heading_one=heading_one,heading_two=heading_two)


#?" HEALTH CARE PROVIDERS ADMIN DASHBOARD"
@accounts.route('/provider/administrative/dashboard',methods=['GET','POST'])
@login_required
@roles_accepted('admin')
def provider_healthcare_dashboard():
    organization = Organization.query.filter_by(id=current_user.user_organization).first()
    
    
    heading_two = 'Admin'
    heading_one = None
    if organization:
        heading_one = organization.organization_name
    else:
        heading_one = "Healthcare Provider"
    return render_template('provider/provider_healthcare_providers_dashboard.html',title='Dashboard',heading_one=heading_one,heading_two=heading_two)
