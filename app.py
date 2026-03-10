from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "Hello, World!"

@app.route('/persons', methods=['GET'])
def get_name():
    return jsonify({'name':'Claus'})

@app.route('/persons/', methods=['POST'])
def set_name():
    req = request.get_json()
    return jsonify(req), 201

if __name__ == "__main__":
    app.run(debug=True)