from flask import Flask, render_template, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    text = data['text'].lower()

    # Simple demo logic
    fake_words = [
        'fake', 'rumour', 'hoax', 'alien',
        'click here', 'lottery', 'miracle', 'shocking'
    ]

    if any(word in text for word in fake_words):
        result = 'FAKE NEWS ❌'
    else:
        result = 'REAL NEWS ✅'

    return jsonify({'prediction': result})

if __name__ == '__main__':
    app.run(debug=True)
