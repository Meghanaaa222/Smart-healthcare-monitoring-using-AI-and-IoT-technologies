import pandas as pd
from catboost import CatBoostClassifier
import joblib
from precise import Precise
import serial
import time


def preprocess_gender(df):
    # Map 'male' to 0 and 'female' to 1
    df['gender'] = df['gender'].apply(lambda x: 0 if x == 'male' else 1)
    return df

def predict_risk(input_data):
    # Load the trained model
    clf = joblib.load('catboost_model.pkl')

    # Preprocess input data
    input_data = preprocess_gender(input_data)

    # Make predictions
    predictions = clf.predict(input_data)

    # Extract the predicted values from the numpy arrays
    predictions = [prediction[0] for prediction in predictions]

    # Define a mapping dictionary for predicted labels
    risk_mapping = {0: 'Low risk of cardiovascular diseases', 1: 'High risk of cardiovascular diseases'}

    # Map the predicted values to meaningful labels
    predicted_labels = [risk_mapping[prediction] for prediction in predictions]

    return predicted_labels

def predictresult(age,gender):
    precise_data = Precise.precise_patient_data(age,gender)

    # Open serial connection
    try:
        ser = serial.Serial('com3', 115200, timeout=1)  # Change '/dev/ttyUSB0' to your Arduino's port
    except serial.SerialException as e:
        print("Failed to open serial port:", e)
        exit()

    valid_data_count = 0  # Counter for valid data received
    start_time = time.time()  # Get the start time
    while True:  # Continue reading until 20 seconds elapsed
        # Read a line from serial
        try:
            line = ser.readline().decode().strip()
        except UnicodeDecodeError:
            print("Failed to decode serial data")
            continue

        # Check if the line is not empty
        if line:
            print("Received:", line)  # Print received line for debugging
            # Parse the data received from Arduino
            data = line.split(', ')
            print("Data:", data)  # Print parsed data for debugging
            if len(data) == 6:  # Ensure all data fields are present
                try:
                    heart_rate = int(data[5].split('=')[1])
                    spo2 = int(data[7].split('=')[1])
                    temperature = float(data[9].split('=')[1])

                    # Check if heart rate and SpO2 are valid
                    if heart_rate != -999 and spo2 != -999:
                        # print(f"Heart Rate: {heart_rate}, SpO2: {spo2}, Temperature: {temperature}")
                        valid_data_count += 1  # Increment valid data count
                except IndexError:
                    print("Data format error, skipping...")
                    continue

        # Check if 20 seconds have elapsed
        if time.time() - start_time >= 10:
            break

    # Close serial connection
    ser.close()

    # Continue with the next code here...

    print("Data collection completed.")

    print(precise_data)

    print("Precising the sensor data")
    # Load test data
    test_data = pd.read_csv('patient_data.csv')  # Replace 'test_data.csv' with the path to your test data file

    # Make predictions
    predictions = predict_risk(test_data)

    # Print predictions
    print("Predicted labels:")
    print(predictions)
    return precise_data,predictions




