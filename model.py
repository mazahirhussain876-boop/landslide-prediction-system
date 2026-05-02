import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load data
df = pd.read_csv('regenerated_landslide_risk_dataset.csv')

# Features and target
X = df[['Temperature (°C)', 'Humidity (%)', 
        'Precipitation (mm)', 'Soil Moisture (%)', 
        'Elevation (m)']]
y = df['Landslide Risk Prediction']

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

# Check accuracy
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("Model Accuracy:", round(accuracy * 100, 2), "%")