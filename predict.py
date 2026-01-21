import pandas as pd
from catboost import CatBoostClassifier
import joblib

def predict(input_data):
    # Load the trained model
    clf = joblib.load('catboost_model.pkl')

    # Preprocess input data if needed
    # For example, convert categorical variables to numerical or perform feature scaling

    # Make predictions
    predictions = clf.predict(input_data)

    # Ensure predictions are single values instead of arrays
    predictions = [prediction[0] for prediction in predictions]

    # Define a mapping dictionary
    risk_mapping = {0: 'Low risk of cardiovascular diseases', 1: 'High risk of cardiovascular diseases'}

    # Map the predicted values to meaningful labels
    predicted_labels = [risk_mapping[prediction] for prediction in predictions]

    return predicted_labels

# if __name__ == "__main__":
#     # Example usage: load test data and make predictions
#     test_data = pd.read_csv('test_data.csv')  # Replace 'test_data.csv' with the path to your test data file
#     predictions = predict(test_data)
#     print(predictions)
if __name__ == "__main__":
    # Example usage: load test data and make predictions
    test_data = pd.read_csv('test_data.csv')  # Replace 'test_data.csv' with the path to your test data file

    # Select one row from the test data for demonstration
    test_record = test_data.iloc[0]  # Select the first row, you can choose any other row index

    # Print the input value (features)
    print("Input data:")
    print(test_record)

    # Prepare the input data for prediction
    input_data = test_record.values.reshape(1, -1)  # Reshape to ensure it's a 2D array

    # Make predictions
    predictions = predict(input_data)

    # Print the output (predicted label)
    print("\nPredicted label:")
    print(predictions[0])  # Assuming there's only one prediction for the single test record
