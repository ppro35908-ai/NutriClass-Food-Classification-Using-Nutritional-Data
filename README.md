# NutriClass-Food-Classification-Using-Nutritional-Data
The aim of your NutriClass model is:  To automatically classify and predict the exact food name based on its nutritional attributes such as calories, protein, fat, carbohydrates, sugar, sodium, cholesterol, and other nutritional metrics.
steps followed
Created data_clean.ipynb file
Data Loading
Data understanding
Data cleaning
Data preprocessing
Feature Engineering
Model Training
Model Evaluation
Model Comparison
Cross validation
Model saving
created nutriclass folder saved nutriclass_model.pkl,scaler.pkl, test_api.py, send_request.py.
test_api.py is the backend server of your project.
Think of it this way:
send_request.py  --->  test_api.py  --->  ML Model
(Client)            (Backend API)       (Prediction)

So test_api.py = Server and send_request.py = Tester/Client.

File	                  Purpose
nutriclass_model.pkl	               Trained ML model
scaler.pkl	                Feature scaling
test_api.py	                Backend Flask API
send_request.py	                API testing client

