from pathogenpulse import db, bcrypt, current_app,user_datastore,security,app
from flask import Blueprint, render_template, redirect, url_for, current_app,request, Response,send_file,make_response, send_from_directory,session
from flask_security import datastore, login_required, current_user,roles_required, login_user, utils,roles_accepted,logout_user


surveillance = Blueprint('surveillance',__name__)

"REALTIME ALERTS"
@surveillance.route('/super/administrative/disease/detection',methods=['GET','POST'])
def super_realtime_alert_disease_detection():
    
    return render_template('super/super_realtime_alert_disease_detection.html',title='Alerts')


@surveillance.route('/super/administrative/geographic/targeting',methods=['GET','POST'])
def super_realtime_geographic_targeting():
    
    return render_template('super/super_realtime_geographic_targeting.html',title='Alerts')


@surveillance.route('/super/administrative/information/sharing',methods=['GET','POST'])
def super_realtime_alert_information_sharing():
    
    return render_template('super/super_realtime_alert_information_sharing.html',title='Alerts')