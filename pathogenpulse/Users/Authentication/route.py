from pathogenpulse import db, bcrypt, current_app,user_datastore,security,app
from flask import Blueprint, render_template, redirect, url_for, current_app,request, Response,send_file,make_response, send_from_directory,session
from flask_security import datastore, login_required, current_user,roles_required, login_user, utils,roles_accepted,logout_user
from pathogenpulse.models import User, Role, roles_users

from ..forms import loginForm

authentication = Blueprint('authentication',__name__)

@authentication.route('/user/logout',methods=['GET','POST'])
def logout():
    logout_user() 
    # flash(f'We are sorry, your account is locked, contact System administrator','danger')
    return redirect(url_for('authentication.login_page'))



@authentication.route('/',methods=['GET','POST'])
# @authentication.route('/sign-in',methods=['GET','POST'])
# @security.login_context_processor
def login_page():
    usersLoginForm = loginForm()
    # if create_user.is_authenticated():
    #     return
    # else:
    #     pass
    
    #? CREATING A DEFAULT ACCOUNT FOR SUPER ADMINISTRATOR
    is_exist = User.query.filter_by(user_type='SuperUser').first()
    if is_exist:
        pass
    else:
        # CREATE A SUPER USER ACCOUNT MY DEFAULT
        default_password = '302921810615' # BlueCrest
        StaffRole1 = 'superuser'
        StaffRole2 = 'superuser-only'
        staff_ID = 'SUP-MAX100'
        staffEmail = 'randallmoore397@gmail.com'
        sex = 'Male'
        first_name = 'Randall'
        middle_name = 'Alexander'
        last_name = 'Moore'
        qualifications = 'BScIT BlueCrest'
        phone1 = '0778065593'
        address = 'St. Mark Junction, Airfield, Sinkor Monrovia'

        # ADDING NEW USER TO USERDATA STORE
        hashed_password = bcrypt.generate_password_hash(default_password).decode('utf-8')
        adduser = user_datastore.create_user(user_id=staff_ID,email=staffEmail,password=hashed_password,first_name=first_name,middle_name=middle_name,last_name=last_name,gender=sex,user_type='SuperUser',profile_picture="default-profile.jpg")
        db.session.commit()

        add_new_role = user_datastore.find_or_create_role(StaffRole1)
        user_datastore.add_role_to_user(adduser, add_new_role)
        db.session.commit()

        return redirect(url_for('authentication.login_page'))
    
    if usersLoginForm.validate_on_submit():
        print("Form submitted successfully")
        user_session = User.query.filter_by(email=usersLoginForm.email.data).first()
                
        if user_session and bcrypt.check_password_hash( user_session.password,usersLoginForm.password.data):
            login_user(user_session,usersLoginForm.remember.data)
            
        return redirect(url_for('accounts.dashboard_switch'))


    return render_template('security/custom_login.html', usersLoginForm=usersLoginForm, title="Login")

    