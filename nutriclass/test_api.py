import joblib
import pandas as pd
from flask import Flask, request, jsonify

# 1. Initialize the Flask application
app = Flask(__name__)

# 2. Load the trained model and scaler
model = joblib.load("nutriclass_model.pkl")
scaler = joblib.load("scaler.pkl")

# 3. Reverse mapping dictionary
reverse_mapping = {
    0: 'Pizza',
    1: 'Ice Cream',
    2: 'Burger',
    3: 'Sushi',
    4: 'Donut',
    5: 'Steak',
    6: 'Apple',
    7: 'Banana',
    8: 'Pasta',
    9: 'Salad'
}

# 4. Create a POST endpoint for making predictions
@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get JSON data sent to the API
        data = request.get_json()

        # Convert incoming data to DataFrame
        input_df = pd.DataFrame([data])

        # Scale input features
        scaled_features = scaler.transform(input_df)

        # Generate prediction
        prediction = model.predict(scaled_features)

        # Convert class number to food name
        food_name = reverse_mapping[int(prediction[0])]

        # Return food name
        return jsonify({'prediction': food_name})

    except Exception as e:
        return jsonify({'error': str(e)}), 400

# 5. Start the local server
if __name__ == '__main__':
    app.run(debug=True, port=5000)
