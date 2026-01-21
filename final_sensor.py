#
#
# import serial
# import csv
#
# # Open serial connection
# try:
#     ser = serial.Serial('/dev/cu.usbmodem1301', 115200, timeout=1)  # Change '/dev/ttyUSB0' to your Arduino's port
# except serial.SerialException as e:
#     print("Failed to open serial port:", e)
#     exit()
#
# # Open CSV file for writing
# with open('data.csv', mode='w', newline='') as file:
#     writer = csv.writer(file)
#     writer.writerow(['Heart Rate', 'SpO2', 'Temperature'])  # Write header row
#
#     valid_data_count = 0  # Counter for valid data received
#     while valid_data_count < 30:  # Continue reading for 30 seconds
#         # Read a line from serial
#         try:
#             line = ser.readline().decode().strip()
#         except UnicodeDecodeError:
#             print("Failed to decode serial data")
#             continue
#
#         # Check if the line is not empty
#         if line:
#             print("Received:", line)  # Print received line for debugging
#             # Parse the data received from Arduino
#             data = line.split(', ')
#             print("Data:", data)  # Print parsed data for debugging
#             if len(data) == 6:  # Ensure all data fields are present
#                 try:
#                     heart_rate = int(data[5].split('=')[1])
#                     spo2 = int(data[7].split('=')[1])
#                     temperature = float(data[9].split('=')[1])
#
#                     # Check if heart rate and SpO2 are valid
#                     if heart_rate != -999 and spo2 != -999:
#                         print(f"Heart Rate: {heart_rate}, SpO2: {spo2}, Temperature: {temperature}")
#                         writer.writerow([heart_rate, spo2, temperature])
#                         valid_data_count += 1  # Increment valid data count
#                 except IndexError:
#                     print("Data format error, skipping...")
#                     continue
#
# # Close serial connection
# ser.close()
#
# print("Data collection completed.")
