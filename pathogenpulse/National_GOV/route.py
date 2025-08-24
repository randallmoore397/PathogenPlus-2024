from pathogenpulse import db, bcrypt, current_app,user_datastore,security,app
from flask import Blueprint, render_template, redirect, url_for, current_app,request, Response,send_file,make_response, send_from_directory,session
from flask_security import datastore, login_required, current_user,roles_required, login_user, utils,roles_accepted,logout_user


government = Blueprint('government',__name__)


" GOVERNMENT DASHBOARD"
@government.route('/government/administrative/dashboard',methods=['GET','POST'])
def government_healthcare_dashboard():
    heading_one = 'Government'
    heading_two = 'Dashboard'
    
    
    return render_template('gov/government_dashboard.html',title='Dashboard',heading_one=heading_one,heading_two=heading_two)
