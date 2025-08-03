import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

# Load dataset
file_path = r"C:\Users\soumi\Downloads\traffic_enriched_permutations.csv"
df = pd.read_csv(file_path)

# ✅ Parse timestamp with correct format to avoid warning
df['timestamp'] = pd.to_datetime(df['timestamp'], format="%d-%m-%Y %H:%M")
df['hour'] = df['timestamp'].dt.hour

# Encode origin and destination
le_origin = LabelEncoder()
le_destination = LabelEncoder()
df['origin_encoded'] = le_origin.fit_transform(df['origin'])
df['destination_encoded'] = le_destination.fit_transform(df['destination'])

# Select features and target
features = ['origin_encoded', 'destination_encoded', 'hour']
target = 'duration_in_traffic_min'

X = df[features]
y = df[target]

# Split into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate the model
y_pred = model.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)
print(f"Mean Absolute Error: {mae:.2f} minutes")

# Define function to predict duration based on user input
def predict_duration(origin, destination, hour):
    origin_code = le_origin.transform([origin])[0]
    destination_code = le_destination.transform([destination])[0]
    input_features = pd.DataFrame([[origin_code, destination_code, hour]], columns=features)
    prediction = model.predict(input_features)[0]
    return round(prediction, 2)

# Example usage
origin_input = "Baner, Pune"
destination_input = "Balewadi, Pune"
hour_input = 9  # e.g., 9 AM

predicted_time = predict_duration(origin_input, destination_input, hour_input)
print(f"Predicted traffic duration: {predicted_time} minutes")


