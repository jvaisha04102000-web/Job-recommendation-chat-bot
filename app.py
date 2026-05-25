from flask import Flask, render_template, request, jsonify
from Chatbot.bot import get_bot_response

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/get', methods=['POST'])
def chatbot():

    user_message = request.json['message']

    reply = get_bot_response(user_message)

    return jsonify({
        "reply": reply
    })

if __name__ == '__main__':
    app.run(debug=True)