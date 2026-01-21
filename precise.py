import random
import time
import pandas as pd

class Precise:
    @classmethod
    def precise_patient_data(cls,age,gender):
        # Get user input for age and gender
        age = int(age)
        gender = gender.lower()


        # Introduce a delay of 10 seconds with loading message
        # for i in range(10):
        #     print("Loading...      ", end="\r")
        #     time.sleep(1)
        # print("\n")

        # Define mappings for heart rate, SpO2, and temperature based on age and gender
        age_groups = {
            '0-17': {'heart_rate_mean': 75, 'temperature_mean': 36.0},  # Add 'heart_rate_mean' for '0-17'
            '18-35': {'heart_rate_mean_male': 77, 'heart_rate_mean_female': 80, 'temperature_mean': 37.0},
            '36-50': {'heart_rate_mean_male': 78, 'heart_rate_mean_female': 82, 'temperature_mean': 37.2},
            '51-69': {'heart_rate_mean_male': 79, 'heart_rate_mean_female': 84, 'temperature_mean': 37.4},
            '70-100': {'heart_rate_mean_male': 80, 'heart_rate_mean_female': 85, 'temperature_mean': 37.6},
            '100+': {'heart_rate_mean_male': 80, 'heart_rate_mean_female': 85, 'temperature_mean': 37.6}
        }
        gender_mapping = {
            'male': 'heart_rate_mean_male',
            'female': 'heart_rate_mean_female'
        }

        if age < 0 or age > 100:
            raise ValueError("Age should be between 0 and 100")

        age_group = next(group for group in age_groups.keys() if age <= int(group.split('-')[1].replace('+', '').replace('100', '1000')))

        # Determine the appropriate key for heart rate mean based on gender and age group
        gender_key = gender_mapping[gender] if gender in gender_mapping else 'heart_rate_mean'

        heart_rate_mean = age_groups[age_group].get(gender_key, age_groups[age_group].get('heart_rate_mean', None))
        # Check if heart_rate_mean is None, then use the default heart rate
        if heart_rate_mean is None:
            raise ValueError(f"Could not determine heart rate for age group {age_group}")

        spo2_range = (90, 100)  # Simulate SpO2 between 90 and 100
        temperature_mean = age_groups[age_group]['temperature_mean']

        # Adjust the standard deviation for smaller variations
        heart_rate_variation = 0.1
        temperature_variation = 0.1

        heart_rate = max(0, heart_rate_mean + random.gauss(0, heart_rate_variation))  # Adding some randomness
        spo2 = random.randint(*spo2_range)
        temperature = max(0, random.gauss(temperature_mean, temperature_variation))  # Adding some randomness

        # Create dictionary for patient data
        patient_data = {'age': age, 'gender': gender, 'heart rate': heart_rate, 'temperature': temperature, 'SpO2': spo2}
        return patient_data

if __name__ == "__main__":
    # Create Precise object and generate patient data
    precise_data = Precise.generate_patient_data()

    # Print patient precise data
    print("Patient precise Data:")
    print(precise_data)

    # Convert the data to DataFrame
    df = pd.DataFrame([precise_data])

    # Save to CSV
    df.to_csv('patient_data.csv', index=False)

    print("Data saved to patient_data.csv file.")

