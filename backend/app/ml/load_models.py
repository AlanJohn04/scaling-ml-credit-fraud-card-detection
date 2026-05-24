import joblib

from tensorflow.keras.models import load_model


rf_model = joblib.load(
    "app/ml/models/random_forest.pkl"
)

xgb_model = joblib.load(
    "app/ml/models/xgboost.pkl"
)

lgbm_model = joblib.load(
    "app/ml/models/lightgbm.pkl"
)

iso_model = joblib.load(
    "app/ml/models/isolation_forest.pkl"
)

scaler = joblib.load(
    "app/ml/models/scaler.pkl"
)

autoencoder = load_model(
    "app/ml/models/autoencoder.keras"
)