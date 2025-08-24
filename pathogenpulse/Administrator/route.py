from pathogenpulse import db, bcrypt, current_app,user_datastore,security,app
from flask import Blueprint, render_template, redirect, url_for, current_app,request, Response,send_file,make_response, send_from_directory,session
from flask_security import datastore, login_required, current_user,roles_required, login_user, utils,roles_accepted,logout_user
from ..HealthCare_Providers.models import Organization

administrator = Blueprint('administrator',__name__)


"ADMINISTRATIVE DASHBOARD"
@administrator.route('/super/administrative/dashboard',methods=['GET','POST'])
def super_admin_dashboard():
    organization = Organization.query.filter_by(id=current_user.user_organization).first()
    
    heading_two = 'Superuser'
    heading_one = None
    if organization:
        heading_one = organization.organization_name
    else:
        heading_one = "Microvision Liberia"
    return render_template('super/super-admin-dashboard.html',title='Dashboard',heading_one=heading_one,heading_two=heading_two)


"SUPER USER PROFILE "
@administrator.route('/super/administrator/user/profile',methods=['GET','POST'])
def super_my_profile():
  
    return render_template('super/super_my_profile.html',title='Providers')


"SUPER USER EDIT ACCOUNT DETAILS "
@administrator.route('/super/administrator/edit/account',methods=['GET','POST'])
def super_edit_account():
  
    return render_template('super/super_edit_account.html',title='Providers')

"SUPER USER PASSWORD RESET "
@administrator.route('/super/administrator/password/reset',methods=['GET','POST'])
def super_password_reset():
  
    return render_template('super/super_password_reset.html',title='Providers')




" SUPER USER HEALTH CARE PROVIDERS HOSPITALS"
@administrator.route('/super/administrator/providers/hospitals',methods=['GET','POST'])
def super_healthcare_providers_hospitals():
  
    return render_template('super/super_healthcare_providers_hospitals.html',title='Providers')


"SUPER USER HEALTH CARE PROVIDERS CLINICS"
@administrator.route('/super/administrator/providers/clinics',methods=['GET','POST'])
def super_healthcare_providers_clinics():
  
    return render_template('super/super_healthcare_providers_clinics.html',title='Providers')

