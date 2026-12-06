
from flask import Flask, request, jsonify, render_template
from pymongo import MongoClient

app = Flask(__name__)

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")

db = client["todo_database"]
collection = db["todo_items"]


# Display To-Do Form
@app.route('/')
def home():
    return render_template('todo.html')


# Submit To-Do Item
@app.route('/submittodoitem', methods=['POST'])
def submit_todo_item():

    item_name = request.form.get('itemName')
    item_description = request.form.get('itemDescription')

    todo_item = {
        "itemName": item_name,
        "itemDescription": item_description
    }

    collection.insert_one(todo_item)

    return jsonify({
        "message": "To-Do item saved successfully!"
    })


if __name__ == '__main__':
    app.run(debug=True)
