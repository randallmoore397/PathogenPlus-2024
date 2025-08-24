from pathogenpulse import app,socketio
# from genesis import app


if __name__ == '__main__':
    app.run(debug=True) # Production
    # app.run(host='0.0.0.0',debug=True) # Production
    # socketio.run(app,host='0.0.0.0',debug=True)
    #  app.run(host='localhost',debug=True) # Development
    
    # app.run(ssl_context='adhoc')
    # app.run()
    # socketio.run(app,use_reloader=True)S