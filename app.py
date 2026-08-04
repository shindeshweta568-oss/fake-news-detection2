from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    text = data.get('text', '').lower()

    fake_words = ['fake', 'alien', 'lottery', 'miracle', 'shocking', 'rumour']

    if any(word in text for word in fake_words):
        result = 'FAKE NEWS ❌'
    else:
        result = 'REAL NEWS ✅'

    return jsonify({'prediction': result})

if __name__ == '__main__':
    app.run(debug=True)
