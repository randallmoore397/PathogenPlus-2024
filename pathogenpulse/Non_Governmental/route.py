from pathogenpulse import db, bcrypt, current_app,user_datastore,security,app
from flask import Blueprint, render_template, redirect, url_for, current_app,request, Response,send_file,make_response, send_from_directory,session
from flask_security import datastore, login_required, current_user,roles_required, login_user, utils,roles_accepted,logout_user


non_governmental = Blueprint('non_governmental',__name__)


" NON-GOVERNMENTAL DASHBOARD"
@non_governmental.route('/non_governmental/administrative/dashboard',methods=['GET','POST'])
def non_governmental_dashboard():
    heading_one = 'NGO'
    heading_two = 'Dashboard'
    
    
    return render_template('ngo/non_governmental_dashboard.html',title='Dashboard',heading_one=heading_one,heading_two=heading_two)
