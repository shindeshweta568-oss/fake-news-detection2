from flask import Flask, render_template, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Open the webpage
@app.route('/')
def home():
    return render_template('index.html')

# Check fake or real news
@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    text = data['text']

    # Temporary prediction logic
    if 'fake' in text.lower():
        result = 'FAKE'
    else:
        result = 'REAL'

    return jsonify({'prediction': result})

if __name__ == '__main__':
    app.run(debug=True)
