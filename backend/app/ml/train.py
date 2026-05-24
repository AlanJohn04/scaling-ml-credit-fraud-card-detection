import pandas as pd
import joblib

from sqlalchemy import text

from sklearn.ensemble import (
    RandomForestClassifier,
    IsolationForest
)

from sklearn.metrics import classification_report

from xgboost import XGBClassifier

from lightgbm import LGBMClassifier

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

from app.database import engine

from app.ml.preprocess import preprocess_data


query = text("""
SELECT * FROM credit_card_transactions
""")

df = pd.read_sql(query, engine)


(
    X_train,
    X_test,
    y_train,
    y_test,
    scaler
) = preprocess_data(df)


# =========================
# RANDOM FOREST
# =========================

rf_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

rf_model.fit(X_train, y_train)

rf_preds = rf_model.predict(X_test)

print("\nRANDOM FOREST REPORT\n")

print(classification_report(y_test, rf_preds))


# =========================
# XGBOOST
# =========================

xgb_model = XGBClassifier(
    eval_metric='logloss'
)

xgb_model.fit(X_train, y_train)

xgb_preds = xgb_model.predict(X_test)

print("\nXGBOOST REPORT\n")

print(classification_report(y_test, xgb_preds))


# =========================
# LIGHTGBM
# =========================

lgbm_model = LGBMClassifier()

lgbm_model.fit(X_train, y_train)

lgbm_preds = lgbm_model.predict(X_test)

print("\nLIGHTGBM REPORT\n")

print(classification_report(y_test, lgbm_preds))


# =========================
# ISOLATION FOREST
# =========================

iso_model = IsolationForest(
    contamination=0.01,
    random_state=42
)

iso_model.fit(X_train)

joblib.dump(
    iso_model,
    "app/ml/models/isolation_forest.pkl"
)


# =========================
# AUTOENCODER
# =========================

autoencoder = Sequential([
    Dense(16, activation="relu", input_shape=(X_train.shape[1],)),
    Dense(8, activation="relu"),
    Dense(16, activation="relu"),
    Dense(X_train.shape[1], activation="sigmoid")
])

autoencoder.compile(
    optimizer="adam",
    loss="mse"
)

autoencoder.fit(
    X_train,
    X_train,
    epochs=5,
    batch_size=32
)

autoencoder.save(
    "app/ml/models/autoencoder.keras"
)


# =========================
# SAVE MODELS
# =========================

joblib.dump(
    rf_model,
    "app/ml/models/random_forest.pkl"
)

joblib.dump(
    xgb_model,
    "app/ml/models/xgboost.pkl"
)

joblib.dump(
    lgbm_model,
    "app/ml/models/lightgbm.pkl"
)

joblib.dump(
    scaler,
    "app/ml/models/scaler.pkl"
)

print("\nALL MODELS SAVED 🚀")