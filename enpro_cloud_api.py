from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    prompt = data.get('prompt', '')

    # Placeholder response - swap with model call later
    response = generate_response(prompt)

    return jsonify({'response': response})

def generate_response(prompt):
    # Temporary logic - replace with local or cloud model logic
    return f"You said: {prompt}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
