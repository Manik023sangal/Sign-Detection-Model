import tkinter as tk
from tkinter import filedialog, messagebox
import cv2
from PIL import Image, ImageTk
import numpy as np
import datetime
import threading
import os

class DummySignLanguageModel:
    def __init__(self):
        self.words = ["Hello", "Yes", "No", "Thanks", "Love"]

    def predict(self, img):
        return np.random.choice(self.words)

def within_operational_time(start=18, end=22):
    """Allow usage only between 6 PM (18) and 10 PM (22)."""
    current_hour = datetime.datetime.now().hour
    return start <= current_hour < end

def ensure_dirs():
    if not os.path.exists("uploads"):
        os.makedirs("uploads")

#GUI
class App:
    def __init__(self, root):
        ensure_dirs()
        self.root = root
        root.title("Sign Language Detection - GUI")
        self.model = None
        self.model_loaded = False

        self.label = tk.Label(root, text="Sign Language Detection", font=("Arial", 16))
        self.label.pack(pady=10)

        self.upload_btn = tk.Button(root, text="Upload Image", command=self.upload_image)
        self.upload_btn.pack(pady=5)

        self.video_btn = tk.Button(root, text="Start Real-Time Video", command=self.start_video)
        self.video_btn.pack(pady=5)

        self.canvas = tk.Label(root)
        self.canvas.pack()

        self.prediction_label = tk.Label(root, text="Prediction: None", font=("Arial", 14))
        self.prediction_label.pack(pady=10)

        self.stop_video = False
        self.cap = None

    def load_model(self):
        if not self.model_loaded:
            self.model = DummySignLanguageModel()
            self.model_loaded = True

    def check_time_permission(self):
        if not within_operational_time():
            messagebox.showerror("Access Denied", "Model is only available between 6 PM - 10 PM")
            return False
        return True

    def upload_image(self):
        if not self.check_time_permission():
            return

        self.load_model()
        file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg;*.png;*.jpeg")])
        if not file_path:
            return

        img = cv2.imread(file_path)
        if img is None:
            messagebox.showerror("Error", "Invalid image")
            return

        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        img_pil = Image.fromarray(img_rgb).resize((300, 300))
        imgtk = ImageTk.PhotoImage(img_pil)
        self.canvas.config(image=imgtk)
        self.canvas.image = imgtk

        prediction = self.model.predict(img)
        self.prediction_label.config(text=f"Prediction: {prediction}")

    def start_video(self):
        if not self.check_time_permission():
            return

        self.load_model()
        self.stop_video = False
        self.cap = cv2.VideoCapture(0)
        threading.Thread(target=self.video_loop).start()

    def video_loop(self):
        while not self.stop_video and self.cap.isOpened():
            ret, frame = self.cap.read()
            if not ret:
                break

            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img_pil = Image.fromarray(frame_rgb).resize((400, 300))
            imgtk = ImageTk.PhotoImage(img_pil)
            self.canvas.config(image=imgtk)
            self.canvas.image = imgtk

            prediction = self.model.predict(frame)
            self.prediction_label.config(text=f"Prediction: {prediction}")

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        if self.cap:
            self.cap.release()

    def stop(self):
        self.stop_video = True
        if self.cap:
            self.cap.release()
        self.root.quit()

# ==============================
# Main Entry
# ==============================
if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.protocol("WM_DELETE_WINDOW", app.stop)
    root.mainloop()
