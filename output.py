# import pandas as pd
# import serial
# import time
#
# # Open serial connection
# try:
#     ser = serial.Serial('/dev/cu.usbmodem1301', 115200, timeout=1)  # Change '/dev/ttyUSB0' to your Arduino's port
# except serial.SerialException as e:
#     print("Failed to open serial port:", e)
#     exit()
#
# # Create an empty list to store the received data
# data_list = []
#
# start_time = time.time()  # Get the current time
#
# while time.time() - start_time < 30:  # Continue reading for 30 seconds
#     # Read a line from serial
#     try:
#         line = ser.readline().decode().strip()
#     except UnicodeDecodeError:
#         print("Failed to decode serial data")
#         continue
#
#     # Check if the line is not empty
#     if line:
#         print("Received:", line)  # Print received line for debugging
#         # Parse the data received from Arduino
#         data = line.split(', ')
#         print("Data:", data)  # Print parsed data for debugging
#         if len(data) >= 6:  # Ensure at least heart rate and SpO2 data are present
#             try:
#                 hr = int(data[2].split('=')[1]) if 'HR' in data[2] else None
#                 spo2 = int(data[4].split('=')[1]) if 'SPO2' in data[4] else None
#                 temperature = float(data[-1].split('=')[1]) if 'temperatureC' in data[-1] else 37
#
#                 # Append the readings to the list
#                 data_list.append({'Heart Rate': hr, 'SpO2': spo2, 'Temperature': temperature})
#
#             except IndexError:
#                 print("Data format error, skipping...")
#                 continue
#
# # Close serial connection
# ser.close()
#
# print("Data collection completed.")
#
# # Create a DataFrame from the list of dictionaries
# data_df = pd.DataFrame(data_list)
#
# # Save the DataFrame to a CSV file
# data_df.to_csv('data_collected.csv', index=False)
#
# # Print the DataFrame
# print("Data collected:")
# print(data_df)


import pandas as pd
import serial
import time
from precise import Precise

# Open serial connection
try:
    ser = serial.Serial('/dev/cu.usbmodem1301', 115200, timeout=1)  # Change '/dev/ttyUSB0' to your Arduino's port
except serial.SerialException as e:
    print("Failed to open serial port:", e)
    exit()

# Create an empty list to store the received data
data_list = []

start_time = time.time()  # Get the current time

data_generator = Precise(age=30, gender='male')  # Example: 30-year-old male

while time.time() - start_time < 30:  # Continue reading for 30 seconds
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
        if len(data) >= 6:  # Ensure at least heart rate and SpO2 data are present
            try:
                hr = int(data[2].split('=')[1]) if 'HR' in data[2] else None
                spo2 = int(data[4].split('=')[1]) if 'SPO2' in data[4] else None
                temperature = float(data[-1].split('=')[1]) if 'temperatureC' in data[-1] else 37

                # Check if data is valid
                if hr is not None and spo2 is not None:
                    # Append the readings to the list
                    data_list.append({'Heart Rate': hr, 'SpO2': spo2, 'Temperature': temperature})
                else:
                    # If data is invalid, generate simulated data
                    simulated_data = data_generator.data_preciser()
                    data_list.append(simulated_data)

            except IndexError:
                print("Data format error, skipping...")
                continue

# Close serial connection
ser.close()

print("Data collection completed.")

# Create a DataFrame from the list of dictionaries
data_df = pd.DataFrame(data_list)

# Save the DataFrame to a CSV file
data_df.to_csv('data_collected.csv', index=False)

# Print the DataFrame
print("Data collected:")
print(data_df)

