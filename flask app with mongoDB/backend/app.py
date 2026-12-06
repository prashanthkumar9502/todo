from flask import Flask,request
from datetime import datetime
from dotenv import load_dotenv
import pymongo
import os

load_dotenv()

MONGO_URI=os.getenv('MONGO_URI')

client=pymongo.MongoClient(MONGO_URI)

db=client.test

collection=db['flask']

app=Flask(__name__)




@app.route('/submit',methods=['POST'])

def submit():
     data=dict(request.form)
     collection.insert_one(data)
     return "Data submitted successfully"

@app.route('/view')
def view():
     data=collection.find()
     data=list(data)
     for i in data:
          print(i)
          del i['_id']

     data={
          'data':data
     }
     return data
    

if __name__=="__main__":
    app.run(debug=True,port=5001)




