import pandas as pd
import numpy as np
import joblib


from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder

df = pd.read_csv("employee.csv")

# Data cleaning
df = df.drop_duplicates(keep="first")
df = df.reset_index(drop=True)

df["Department"] = df["Department"].str.strip().str.upper()
df["City"] = df["City"].str.strip().str.title()

df["Salary"] = df["Salary"].str.replace("[$,]", "", regex=True)
df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")

df.loc[df["Age"] == 150, "Age"] = np.nan

# Numerical pipeline
numerical_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# Categorical pipeline
categorical_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

# Select columns
numerical_columns = ["Age", "Salary", "Experience"]
categorical_columns = ["Department", "City"]

# Combine pipelines
preprocessor = ColumnTransformer(transformers=[
    ("numerical", numerical_pipeline, numerical_columns),
    ("categorical", categorical_pipeline, categorical_columns)
])

# Split data
x_train, x_test = train_test_split(
    df, test_size=0.2, random_state=42
)

# Apply preprocessing
train_processed = preprocessor.fit_transform(x_train)
test_processed = preprocessor.transform(x_test)

pd.set_option("display.max_columns", None)

columns = preprocessor.get_feature_names_out()

train_df = pd.DataFrame(train_processed, columns=columns)
test_df = pd.DataFrame(test_processed, columns=columns)

train_df.to_csv("train_processed.csv", index=False)
test_df.to_csv("test_processed.csv", index=False)

joblib.dump(preprocessor, "preprocessor.joblib")

loaded_pipeline = joblib.load("preprocessor.joblib")

result = loaded_pipeline.transform(x_test)

print(train_df)
print("Training shape:", train_df.shape)
print("Testing shape:", test_df.shape)

np.testing.assert_allclose(result, test_processed)
print("Saved pipeline verified successfully!")