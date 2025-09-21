from flask import Flask, render_template, request, jsonify
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB

app = Flask(__name__)

# Load dataset
file_path = 'C:/Users/modi0/Desktop/spam detector/Spam-Email-Detector/spam.csv'
data = pd.read_csv(file_path, encoding='latin-1')
data = data[['v1', 'v2']]  
data.columns = ['label', 'message']  
data['label'] = data['label'].map({'ham': 0, 'spam': 1})

# Train model
X_train, X_test, y_train, y_test = train_test_split(
    data['message'], data['label'], test_size=0.2, random_state=42
)

vectorizer = CountVectorizer(stop_words='english')
X_train_vectors = vectorizer.fit_transform(X_train)
X_test_vectors = vectorizer.transform(X_test)

model = MultinomialNB()
model.fit(X_train_vectors, y_train)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    content = request.get_json()
    user_message = content['text']
    user_vector = vectorizer.transform([user_message])
    prediction = model.predict(user_vector)[0]
    result = "Spam" if prediction == 1 else "Ham"
    return jsonify({"result": result})

if __name__ == '__main__':
    app.run(debug=True)
