import tkinter as tk
from tkinter import ttk, filedialog
from PIL import Image, ImageTk
import cv2
import numpy as np
from keras.models import load_model
from tkinter import Scrollbar
from io import StringIO
import sys
import cv2
import numpy as np
from keras.models import load_model

global msummary

def videopredict(vpath):
    categories_labels = {'Fighting': 0, 'Shoplifting': 1, 'Abuse': 2, 'Arrest': 3, 'Shooting': 4, 'Robbery': 5,
                         'Explosion': 6}
    labels_categories = {v: k for k, v in categories_labels.items()}  # reverse dictionary for label lookup

    # Load the trained model
    model = load_model('CNN_LSTM.h5')

    def predict_image(image):
        # Resize the image
        image = cv2.resize(image, (50, 50))

        # Reshape the image to 4D array for CNN and LSTM input
        image_cnn = image.reshape((1,) + image.shape + (1,))
        image_lstm = image.reshape((1,) + (-1, 1))

        # Use the model to predict the category of the image
        prediction = model.predict([image_cnn, image_lstm])

        # Find the category with the highest probability
        label = np.argmax(prediction)

        # Return the name of the category
        return labels_categories[label]

    def extract_and_predict(video_path):
        # Open the video
        cap = cv2.VideoCapture(video_path)

        # Get the video's frame width and height
        frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

        # Create VideoWriter object to write the output video
        output_video = cv2.VideoWriter('predicted_video.mp4', cv2.VideoWriter_fourcc(*'mp4v'), 30,
                                       (frame_width, frame_height))

        # Predict the category of each frame and display it on the video
        last_category = None  # variable to keep track of the last predicted category
        frame_count = 0
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break
            frame_count += 1
            gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            category = predict_image(gray_frame)

            # Draw category text onto the frame
            font = cv2.FONT_HERSHEY_SIMPLEX
            cv2.putText(frame, category, (50, 50), font, 1, (255, 255, 255), 2, cv2.LINE_AA)

            # Display the frame with category text
            cv2.imshow('Frame', frame)
            cv2.waitKey(25)  # Adjust the waitKey time as needed

            print('Frame', frame_count, 'Category:', category)

            # Write the frame with category text to the output video
            output_video.write(frame)

        cap.release()
        output_video.release()
        cv2.destroyAllWindows()

    # Test the function
    video_path = vpath
        # "Suspicious Activity Videos/Stealing/Stealing002_x264.mp4/Stealing002_x264_28.mp4"  # Replace with your video path
    extract_and_predict(video_path)

def show_frame(frame):
    # Hide all frames
    for frm in all_frames:
        frm.pack_forget()

    # Show the selected frame
    frame.pack()

def on_button1_click():
    global msummary

    model = load_model('CNN_LSTM.h5')
    model.summary()

    old_stdout = sys.stdout
    sys.stdout = StringIO()
    model.summary()
    summary_string = sys.stdout.getvalue()
    sys.stdout = old_stdout

    # Update the text of the text widget
    text_widget.delete(1.0, tk.END)  # Clear previous content
    text_widget.insert(tk.END, summary_string)
    show_frame(frame1)



def on_button2_click():
    image_paths = ["accuracyCNN_LSTM.png", "lossCNN_LSTM.png", "confusion matrix2CNN_LSTM.png"]
    for path in image_paths:
        img = Image.open(path)
        img.show()


def on_button3_click():
    videopredict('video1.mp4')
    # result_label.config(text="Button 3 Clicked!")
    # show_frame(frame3)

def on_button4_click():
    videopredict('video2.mp4')
    # result_label.config(text="Button 4 Clicked!")
    # show_frame(frame4)

def on_button5_click():
    videopredict('video3.mp4')
    # result_label.config(text="Button 3 Clicked!")
    # show_frame(frame3)


def upload_file():
    file_path = filedialog.askopenfilename()
    if file_path:
        result_label.config(text=f"File uploaded: {file_path}")

# Create the main window
root = tk.Tk()
root.title("Tkinter GUI Example")
root.geometry("1300x1500")
root.configure(bg="black")
custom_font1 = ("Cooper Black", 15)

custom_font = ("Cooper Black", 12)
style = ttk.Style()
style.configure('My.TFrame', background='black')

# Create label
label = tk.Label(root, text="Suspicious Activity Detection with Multi Modal Sensor Integration", fg="white", bg="black", font=custom_font1)
label.place(x=10, y=5)

# Create buttons
button1 = tk.Button(root, text="Model Training", command=on_button1_click, bg="red", fg="white", font=custom_font)
button1.place(x=600, y=60)

button2 = tk.Button(root, text="Evaluation Matrix", command=on_button2_click, bg="red", fg="white", font=custom_font)
button2.place(x=750, y=60)

button3 = tk.Button(root, text="Prediction 1", command=on_button3_click, bg="red", fg="white", font=custom_font)
button3.place(x=925, y=60)

button4 = tk.Button(root, text="Prediction 2", command=on_button4_click, bg="red", fg="white", font=custom_font)
button4.place(x=1050, y=60)

button5 = tk.Button(root, text="Prediction 3", command=on_button5_click, bg="red", fg="white", font=custom_font)
button5.place(x=1175, y=60)

# Create a Canvas to draw the line
canvas = tk.Canvas(root, bg="black", height=1, width=1290)
canvas.place(x=1, y=100)

# Draw a horizontal line
canvas.create_line(0, 1, 380, 1, fill="white", width=1)

# Center the frames within the main window
center_frame = tk.Frame(root, bg="white")
center_frame.pack(expand=True)



# Create Frame 1 components
frame1 = ttk.Frame(center_frame, padding=(50, 50, 50, 50), borderwidth=2, relief="solid")

scrollbar = Scrollbar(frame1, orient="vertical")
text_widget = tk.Text(frame1, width=80, height=20, yscrollcommand=scrollbar.set)
scrollbar.config(command=text_widget.yview)
scrollbar.pack(side="right", fill="y")
text_widget.pack()
# label1 = tk.Label(frame1,  font=custom_font)
# label1.pack(side=tk.TOP, pady=10)

# Create Frame 2 components
frame2 = ttk.Frame(center_frame, padding=(10, 10, 10, 10), borderwidth=2, relief="solid")
# image_labels = []
# for _ in range(3):
#     label = tk.Label(root)
#     label.pack(padx=10, pady=10)
#     image_labels.append(label)


# Create Frame 3 components
frame3 = ttk.Frame(center_frame, padding=(10, 10, 10, 10), borderwidth=2, relief="solid")
label3 = tk.Label(frame3, text="This is Frame 3", font=custom_font)
label3.pack(side=tk.TOP, pady=10)
upload_button = tk.Button(frame3, text="Upload File", command=upload_file)
upload_button.pack()

# Create Frame 4 components
frame4 = ttk.Frame(center_frame, padding=(10, 10, 10, 10), borderwidth=2, relief="solid")
label4 = tk.Label(frame4, text="This is Frame 4", font=custom_font)
label4.pack(side=tk.TOP, pady=10)
# Load and display an image in frame4 (Replace 'your_image_path.jpg' with the actual path to your image)
image_path = 'imgbg.jpeg'
img = Image.open(image_path)
img = img.resize((100, 100), Image.ANTIALIAS)
photo = ImageTk.PhotoImage(img)
image_label = tk.Label(frame4, image=photo)
image_label.photo = photo  # To prevent image from being garbage collected
image_label.pack(side=tk.LEFT, padx=10)

# Create a result label
result_label = tk.Label(root, text="", font=custom_font)
result_label.pack(pady=10)

# List of all frames
all_frames = [frame1, frame2, frame3, frame4]

# Start the main loop
root.mainloop()
