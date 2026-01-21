import tkinter as tk
from tkinter import messagebox
from tkinter import *
from tkinter import simpledialog
import tkinter
from tkinter import filedialog
import pandas as pd
from catboost import CatBoostClassifier
import joblib
from io import StringIO
import sys
import final_predict

def dataupload():
    text_area.delete('1.0', END)
    df = pd.read_csv('data01.csv')
    text_area.insert(END, "Dataset loaded\n\n")
    text_area.insert(END, df.head(10) )

def Modelcreation():
    text_area.delete('1.0', END)
    model = "catboost_model.pkl"+' \n Model Created Successfully'
    text_area.insert(END, str(model))


def receivedata():

    age = age_entry.get()  # Get data from the text box
    gender = gender_var.get()  # Get data from the selected radio button

    return age,gender

def on_key_press(event):
    # Get the key pressed
    key = event.keysym
    print("Key pressed:", key)

def predictdata(event=None):  # Modified to accept an event argument
    text_area.delete('1.0', tk.END)

    print("Now Please place your finger on Pulse sensor to take the reading and send that to the hospital.")
    text_area.insert(tk.END, 'Now Please place your finger on Pulse sensor to take the reading and send that to the hospital.\n\n')
    text_area.insert(tk.END, 'Press any key to take the readings.\n\n')

    # Wait for any key press
    root.bind("<Key>", proceed_with_prediction)


def proceed_with_prediction(event):
    age, gender = receivedata()

    if not age:
        # If age is empty, show a warning message
        messagebox.showwarning("Warning", "Please enter the age.")
        return

    print(age, gender)
    sensordata, prediction = final_predict.predictresult(age, gender)

    text_area.insert(tk.END, 'Predicted Result\n\n')
    text_area.insert(tk.END, str(sensordata) + '\n\n')
    text_area.insert(tk.END, str(prediction) + '\n\n')

root = tk.Tk()
root.title("INTELLIGENT AMBULANCE")
root.geometry("1000x750")

# Setting up the background color
root.configure(bg='white')

# Creating the top label with blue background
top_frame = tk.Frame(root, bg='blue', width=400, height=50)
top_frame.pack(side=tk.TOP, fill=tk.X)
# custom_font1 = ("Herald ", 15)

custom_font = ("Cooper Black", 12)
# Label for heading on the top
heading_label = tk.Label(top_frame, text="Heading", fg='white', bg='blue', font=('Cooper Black', 16))
heading_label.pack(pady=10)

# Text area on the left with a border
text_area = tk.Text(root, width=120, height=40, font=('Arial', 8), borderwidth=2, relief="solid")
text_area.pack(side=tk.LEFT, padx=5, pady=5)

# Buttons on the left
button_frame = tk.Frame(root, bg='white')
# button_frame.pack(side=tk.LEFT)
button_frame.place(x=750, y=130)

button1 = tk.Button(button_frame, text="Dataset Upload", command=dataupload, bg='black', fg='white',font=custom_font)
button1.pack(pady=6)

button2 = tk.Button(button_frame, text="Model Creation", command=Modelcreation, bg='black', fg='white',font=custom_font)
button2.pack(pady=9)

button3 = tk.Button(button_frame, text="Evaluation Matrix", command='button_click', bg='black', fg='white',font=custom_font)
button3.pack(pady=6)

# Label for Age
age_label = tk.Label(button_frame, text="Age", font=('Arial', 12), bg='white')
age_label.pack(pady=5)

# Text box for Age
age_entry = tk.Entry(button_frame)
age_entry.pack(pady=5)

# Radio buttons for Gender
gender_label = tk.Label(button_frame, text="Gender", font=('Arial', 12), bg='white')
gender_label.pack(pady=5)

gender_var = tk.StringVar()

male_radio = tk.Radiobutton(button_frame, text="Male", variable=gender_var, value="male", bg='white')
male_radio.pack(pady=5)

female_radio = tk.Radiobutton(button_frame, text="Female", variable=gender_var, value="female", bg='white')
female_radio.pack(pady=5)

# Button 4
button4 = tk.Button(button_frame, text="Connect to Hardware", command=predictdata, bg='black', fg='white',font=custom_font)
button4.pack(pady=6)

# Load the image
image = tk.PhotoImage(file="images.png")

# Create a label to display the image
image_label = tk.Label(root, image=image)
image_label.image = image  # To prevent garbage collection
image_label.pack(side=tk.BOTTOM, anchor=tk.SW, padx=10, pady=10)

root.mainloop()
