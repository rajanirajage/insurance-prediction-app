import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_squared_error, r2_score
import joblib

# Load dataset
data = pd.read_csv("data\insurance_Prediction.csv", na_values=["", " ", "NA", "NaN", "nan", None])

#  Features and target
X = data.drop("charges", axis=1)
y = data["charges"]

#  Drop rows with missing target values
if y.isnull().sum() > 0:
    X = X[~y.isnull()]
    y = y[~y.isnull()]

# Identify numeric and categorical columns
numeric_cols = X.select_dtypes(include=["int64", "float64"]).columns.tolist()
categorical_cols = X.select_dtypes(include=["object"]).columns.tolist()

# Column transformer: encode categoricals only
preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown="ignore", drop="first"), categorical_cols)
    ],
    remainder="passthrough"  # numeric columns go as-is, with NaNs
)

# Model pipeline with NaN-tolerant regressor
model = Pipeline([
    ("preprocessor", preprocessor),
    ("regressor", HistGradientBoostingRegressor())
])

#  Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train the model
model.fit(X_train, y_train)

#  Predictions and evaluation
y_pred = model.predict(X_test)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"\n Training done!\nMSE: {mse:.2f}\nR2 Score: {r2:.2f}")

#  Save model
joblib.dump(model, "insurance_model_pipeline.pkl")
print("\n Model saved as 'insurance_model_pipeline.pkl'")
