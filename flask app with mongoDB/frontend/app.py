from flask import Flask,render_template,request
from datetime import datetime
import requests
# backend_url='http://@app.route('/view')
BACKEND_URL='http://127.0.0.1:5001'

app=Flask(__name__)


@app.route('/')
def  home():
     date=datetime.today().strftime("%A")
     time=datetime.now().strftime("%H:%M%S")

     return render_template('index.html',date=date,time=time)

@app.route('/submit',methods=['POST'])

def submit():
     data=dict(request.form)
     requests.post(BACKEND_URL+'/submit',data=data)

     return "Data submitted successfully"     
    

if __name__=="__main__":
    app.run(debug=True)




