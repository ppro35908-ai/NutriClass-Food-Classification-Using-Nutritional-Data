import requests

# Corrected local API URL and endpoint port
url = "http://127.0.0.1:5000/predict"


# Data dictionary containing your model's exact features
sample_food_data = {
    "sodium": 20,
    "cholesterol": 0,
    "serving_size": 100,
    "sugar": 15,
    "is_gluten_free": 1,
    "calories": 90,
    "glycemic_index": 40,
    "protein": 1,
    "fat": 0,
    "water_content": 85,
    "carbs": 25,
    "fiber": 4
}

# Send the post request to your live Flask app
response = requests.post(url, json=sample_food_data)

# Print out what the model predicts
print("API Response Status Code:", response.status_code)
print("Predicted Class Output:", response.json())
