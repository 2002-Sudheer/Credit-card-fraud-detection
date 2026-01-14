from flask import Blueprint, render_template, request, session, redirect, url_for, current_app
import pickle
import numpy as np
import mysql.connector
import logging
from sklearn.preprocessing import LabelEncoder
from datetime import datetime
from config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME

ml = Blueprint("ml", __name__)
logging.basicConfig(level=logging.DEBUG)

# Load ML model
try:
    with open("Fraud_Shield12.pkl", "rb") as model_file:
        model = pickle.load(model_file)
    if not hasattr(model, "predict"):
        raise ValueError("❌ Loaded object is not a trained model!")
    print("✅ Model loaded successfully!")
except Exception as e:
    print(f"❌ Error loading model: {e}")
    model = None

# DB connection
def get_db_connection():
    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )

# Show input form
@ml.route("/myform", methods=["GET"], endpoint="input_form")
def myform():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))
    return render_template("myform.html", app=current_app)

# Handle prediction
@ml.route("/predict", methods=["POST"])
def predict():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if model is None:
        return "❌ Model not loaded properly!", 500

    try:
        # Convert dates to timestamps
        transaction_date_time = datetime.strptime(request.form["transaction_date_time"], "%Y-%m-%d").timestamp()
        dob = datetime.strptime(request.form["dob"], "%Y-%m-%d").timestamp()

        # Collect form input
        data = {
            "transaction_date_time": transaction_date_time,
            "merchant_name": request.form["merchant_name"],
            "category_of_merchant": request.form["category_of_merchant"],
            "amount": float(request.form["amount"]),
            "city": request.form["city"],
            "state": request.form["state"],
            "purchase_latitude": float(request.form["purchase_latitude"]),
            "purchase_longitude": float(request.form["purchase_longitude"]),
            "city_pop": float(request.form["city_pop"]),
            "job": request.form["job"],
            "dob": dob,
            "transaction_number": int(request.form["transaction_number"]),
            "merch_lat": float(request.form["merch_lat"])
        }

        # Encode categorical fields
        categorical_cols = ["merchant_name", "category_of_merchant", "city", "state", "job"]
        for col in categorical_cols:
            le = LabelEncoder()
            data[col] = int(le.fit_transform([data[col]])[0])  # cast to int

        # Prepare features for ML model
        input_features = np.array([[
            data["transaction_date_time"],
            data["merchant_name"],
            data["category_of_merchant"],
            data["amount"],
            data["city"],
            data["state"],
            data["purchase_latitude"],
            data["purchase_longitude"],
            data["city_pop"],
            data["job"],
            data["dob"],
            data["transaction_number"],
            data["merch_lat"]
        ]])

        # Predict
        prediction = model.predict(input_features)
        predicted_result = int(prediction[0])

        # Map prediction to readable label
        if predicted_result == 1:
            result_label = "Fraudulent"
        else:
            result_label = "Not Fraudulent"

        # Prepare DB values
        db_values = (
            int(data["transaction_date_time"]),
            int(data["merchant_name"]),
            int(data["category_of_merchant"]),
            float(data["amount"]),
            int(data["city"]),
            int(data["state"]),
            float(data["purchase_latitude"]),
            float(data["purchase_longitude"]),
            float(data["city_pop"]),
            int(data["job"]),
            int(data["dob"]),
            int(data["transaction_number"]),
            float(data["merch_lat"]),
            result_label
        )

        # Insert into DB
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute(
            """
            INSERT INTO credit_card_transactions (
                transaction_date_time,
                merchant_name,
                category_of_merchant,
                amount,
                city,
                state,
                purchase_latitude,
                purchase_longitude,
                city_pop,
                job,
                dob,
                transaction_number,
                merch_lat,
                prediction
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """,
            db_values
        )
        db.commit()
        cursor.close()
        db.close()

        # Render result page
        return render_template("result.html", prediction=result_label)

    except ValueError as e:
        return f"❌ Invalid input: {e}", 400
    except Exception as e:
        current_app.logger.error(f"❌ Error: {e}")
        return f"❌ Error: {e}", 500
