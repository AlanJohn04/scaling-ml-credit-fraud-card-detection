from fastapi import FastAPI,UploadFile, File
# from app.config import DATABASE_URL
from app.database import SessionLocal, engine, Base
# from app.models import CreditCardTransaction
from app.upload import upload_csv_to_db
import os
import shutil
from prometheus_client import Counter
from prometheus_client import generate_latest
from fastapi.responses import Response
prediction_counter = Counter(
    "fraud_predictions_total",
    "Total fraud prediction requests"
)
from fastapi.middleware.cors import CORSMiddleware
# Create the database tables
Base.metadata.create_all(bind=engine)
app = FastAPI()
app.add_middleware(
    CORSMiddleware,

    allow_origins=[
        "http://localhost:3000"
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)
@app.get("/")
def read_root():
    return {"message":"credit card fraud detection API running"}

@app.post("/upload/")
async def upload_csv(file: UploadFile = File(...)):

    file_location = f"datasets/{file.filename}"
    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    db = SessionLocal()
    upload_csv_to_db(db, file_location)
    db.close()
    return {"message": f"Successfully uploaded {file.filename} and stored in database."}

import numpy as np

from app.schema import TransactionInput

from app.ml.load_models import (
    rf_model,
    xgb_model,
    lgbm_model,
    iso_model,
    scaler
)

@app.post("/predict")
def predict(transaction: TransactionInput):
    prediction_counter.inc()

    features = np.array([[
        transaction.time,
        transaction.amount,
        transaction.v1,
        transaction.v2,
        transaction.v3,
        transaction.v4,
        transaction.v5
    ]])

    scaled_features = scaler.transform(features)

    rf_prediction = rf_model.predict(scaled_features)[0]

    xgb_prediction = xgb_model.predict(scaled_features)[0]

    lgbm_prediction = lgbm_model.predict(scaled_features)[0]

    iso_prediction = iso_model.predict(scaled_features)[0]

    return {

        "random_forest": int(rf_prediction),

        "xgboost": int(xgb_prediction),

        "lightgbm": int(lgbm_prediction),

        "isolation_forest": int(iso_prediction)

    }

@app.get("/metrics")
def metrics():

    return Response(
        generate_latest(),
        media_type="text/plain"
    )





