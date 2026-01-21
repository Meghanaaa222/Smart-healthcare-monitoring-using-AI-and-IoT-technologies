import serial

# Define the serial port and baud rate.
ser = serial.Serial('/dev/cu.usbmodem1301', 115200)  # Change '/dev/cu.usbmodem1301' to your port name

try:
    while True:
        # Read data from serial
        data = ser.readline().decode('utf-8').strip()

        # Check if the received data starts with "DATA,"
        if data.startswith("DATA,"):
            # Split the data by comma
            parts = data.split(',')

            # Check if the data has all required parts
            if len(parts) >= 7:
                # Extract values
                red_value = parts[1]
                ir_value = parts[2]
                heart_rate = parts[3]
                valid_heart_rate = parts[4]
                spo2 = parts[5]
                valid_spo2 = parts[6]

                # Print the values
                print("Red Value:", red_value)
                print("IR Value:", ir_value)
                print("Heart Rate:", heart_rate)
                print("Valid Heart Rate:", valid_heart_rate)
                print("SPO2:", spo2)
                print("Valid SPO2:", valid_spo2)
                print()  # Add a blank line for clarity
            else:
                print("Incomplete data received:", data)
        else:
            print("Invalid data received:", data)

except serial.SerialException as e:
    print("Serial port error:", e)
except KeyboardInterrupt:
    ser.close()  # Close serial port on Ctrl+C
    print("Serial port closed")
