from flask import Flask, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

# Memory paths
MEMORY_DIR = "memory"
SHORT_TERM_MEMORY = os.path.join(MEMORY_DIR, "short_term_memory.txt")
LONG_TERM_MEMORY = os.path.join(MEMORY_DIR, "long_term_memory.txt")  # Optional

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    prompt = data.get('prompt', '')

    # Pull recent memory (last 5 lines)
    short_term_context = read_last_lines(SHORT_TERM_MEMORY, 5)

    # Combine memory with user input
    full_prompt = f"{short_term_context}\nUser: {prompt}\nAI:"

    # Get AI response (placeholder)
    response = generate_response(full_prompt)

    # Save to short-term memory
    append_to_memory(SHORT_TERM_MEMORY, f"User: {prompt}\nAI: {response}\n")

    return jsonify({'response': response})


def generate_response(prompt):
    # Placeholder — replace this later with real model
    return f"(AI simulated) {prompt[-50:]}"


def read_last_lines(file_path, num_lines):
    try:
        with open(file_path, 'r') as f:
            lines = f.readlines()
            return ''.join(lines[-num_lines:])
    except FileNotFoundError:
        return ''


def append_to_memory(file_path, text):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, 'a') as f:
        f.write(text.strip() + "\n")


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)