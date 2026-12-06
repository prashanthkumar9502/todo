from flask import Flask, jsonify
import json

app = Flask(__name__)

@app.route('/api',methods=['GET'])

def api():
    with open('data.json','r') as file:
        data=json.load(file)
        print(data)
    
    return jsonify(data)

if __name__=='__main__':
    app.run(debug=True)