import joblib
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Load your trained model and vectorizer
model = joblib.load('fake_news_model.pkl')
vectorizer = joblib.load('tfidf_vectorizer.pkl')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    text = data['text']

    # Convert text to TF-IDF features
    transformed_text = vectorizer.transform([text])

    # Predict
    prediction = model.predict(transformed_text)[0]

    # Convert numeric output to label
    if prediction == 1:
        result = 'REAL'
    else:
        result = 'FAKE'

    return jsonify({'prediction': result})

if __name__ == '__main__':
    app.run(debug=True)
