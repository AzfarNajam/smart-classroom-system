import tkinter as tk
from tkinter import messagebox, ttk, simpledialog
import cv2
import os
import csv
import pandas as pd
import datetime
import time
import yagmail
from threading import Thread
from PIL import Image, ImageTk
import numpy as np
from Recognize import recognize_attendence
from tkinter import simpledialog
import mysql.connector
import config

# Function to check if input is a number (used in Capture Faces)
def is_number(s):
    try:
        float(s)
        return True
    except ValueError:
        return False
    
def ask_password():
    root = tk.Tk()
    root.withdraw()  # Hide the root window
    password = simpledialog.askstring("Password", "Enter the security key:", show='*', parent=root)
    root.destroy()  # Destroy the root window
    return password

class MainAppGUI:



    db_config = config.DB_CONFIG
        
    def __init__(self, master):

        # Check for security key before initializing the GUI
        security_key = config.SECURITY_KEY
        input_password = ask_password()

        if input_password != security_key:
            messagebox.showerror("Error", "Incorrect security key!")
            master.destroy()  # Exit the application if the security key is wrong
            return

        self.master = master
        self.master.title("Face Recognition Attendance System")
        self.master.geometry("600x500")
        self.master.configure(bg='#2b2b2b')

        icon_path = "icons/"
        self.suffa_logo = ImageTk.PhotoImage(Image.open(icon_path + "suffa.png").resize((100, 100))) 
        self.app_logo = ImageTk.PhotoImage(Image.open(icon_path + "logo.png").resize((100, 100)))  

        self.label_suffa_logo = tk.Label(self.master, image=self.suffa_logo, bg='#2b2b2b')
        self.label_suffa_logo.place(relx=0, rely=0, anchor='nw')

        self.label_app_logo = tk.Label(self.master, image=self.app_logo, bg='#2b2b2b')
        self.label_app_logo.place(relx=1, rely=0, anchor='ne')

        # Add title in the middle
        self.label_title = tk.Label(self.master, text="SMART CLASSROOM SYSTEM", fg='#FFFFFF', bg='#2b2b2b', font=('Helvetica', 14, 'bold'))
        self.label_title.place(relx=0.5, rely=0.1, anchor='center')


        # Styling
        style = ttk.Style(self.master)
        style.theme_use('clam')

        # Custom Colors
        primary_color = '#334155'  # Dark blue-gray
        secondary_color = '#64748B'  # Lighter blue-gray
        accent_color = '#10B981'  # Green for accents
        text_color = '#FFFFFF'  # White for text

        # Frame Style
        style.configure('TFrame', background=primary_color)

        # Button Style
        style.configure('TButton', font=('Helvetica', 12, 'bold'), borderwidth='4', foreground=text_color, background=secondary_color)
        style.map('TButton',
                foreground=[('active', text_color)],
                background=[('active', accent_color)])
        

        # Label Style
        style.configure('TLabel', background=primary_color, foreground=text_color, font=('Helvetica', 12))

        # Entry Style (for input fields)
        style.configure('TEntry', foreground='#000000', fieldbackground='#FFFFFF')

        # Combobox Style
        style.configure('TCombobox', foreground='#000000', fieldbackground='#FFFFFF')
        style.map('TCombobox', fieldbackground=[('readonly', '#FFFFFF')])

# Optionally, set a custom layout for specific widgets if needed
        # Role Selection Panel
        self.role_selection_panel = ttk.Frame(self.master, padding="40 40 40 40", style='TFrame')
        self.role_selection_panel.pack(expand=True)
        
        # Main Frame (Initially hidden)
        self.main_frame = ttk.Frame(self.master, padding="40 40 40 40", style='TFrame')      

        ttk.Button(self.role_selection_panel, text="Admin", command=self.prompt_admin_password, style='TButton').pack(pady=10)
        ttk.Button(self.role_selection_panel, text="Teacher", command=self.load_teacher_panel, style='TButton').pack(pady=10)

    def prompt_admin_password(self):
        password = simpledialog.askstring("Password", "Enter the admin password:", show='*')
        if password == config.ADMIN_PASSWORD:
            self.load_admin_panel()
        else:
            messagebox.showerror("Error", "The password you entered is incorrect.")




    def load_admin_panel(self):
        self.role_selection_panel.pack_forget()  # Hide role selection panel
        self.main_frame.pack(expand=True)  # Show admin options
       
       
        
        # Button setup
        button_texts = ["Student Management", "Check Camera", "Capture Faces", "Recognize/Attendance", "Train Images", "Quit"]
        button_commands = [self.load_student_management_panel, self.check_camera, self.capture_faces, self.recognize_attendance, self.train_images, self.quit_application]
        

        for i, (text, cmd) in enumerate(zip(button_texts, button_commands)):
            btn = ttk.Button(self.main_frame, text=text, compound=tk.LEFT, command=cmd, style='TButton')
            btn.grid(column=0, row=i, sticky=(tk.W, tk.E), pady=10, padx=20)
            btn.bind("<Enter>", self.on_enter)
            btn.bind("<Leave>", self.on_leave)

   

    def load_student_management_panel(self):
        # Hide the admin panel and show student management options
        self.main_frame.pack_forget()
        self.student_management_frame = ttk.Frame(self.master, padding="30 30 30 30", style='TFrame')
        self.student_management_frame.pack(expand=True)
    
        # Define buttons for student management
        management_button_texts = ["Delete Student Information", "Show Registered Students"]
        management_button_commands = [self.delete_student_information, self.show_registered_students]
    
        
        
        for i, (text, cmd) in enumerate(zip(management_button_texts, management_button_commands)):
            btn = ttk.Button(self.student_management_frame, text=text, command=cmd, style='TButton')
            btn.grid(column=0, row=i, sticky=(tk.W, tk.E), pady=10, padx=20)


    def on_enter(self, event):
        event.widget.configure(style="Hover.TButton")

    def on_leave(self, event):
        event.widget.configure(style="TButton")

    def show_role_selection_panel(self):
        self.main_frame.pack_forget()
        self.teacher_panel.pack_forget()  # Ensure the teacher panel is also hidden if it was previously shown
        self.role_selection_panel.pack(expand=True)


    
    def connect_to_db(self):
        return mysql.connector.connect(
            host=self.db_config['host'],
            user=self.db_config['user'],
            password=self.db_config['password'],
            database=self.db_config['database']
        )

    def get_teachers_list(self):
        conn = self.connect_to_db()
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM teachers")
        teachers = cursor.fetchall()
        cursor.close()
        conn.close()
        return [teacher[0] for teacher in teachers]
    
    def get_teacher_email(self, teacher_name):
        conn = self.connect_to_db()
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT email FROM teachers WHERE name = %s", (teacher_name,))
            result = cursor.fetchone()
        # Ensure all results are consumed if there are more (for stored procedures or multiple result sets)
            while cursor.nextset():
                pass  # You can also fetch the results if needed
            return result[0] if result else None
        except mysql.connector.Error as err:
            print("Error: ", err)
            return None
        finally:
        # Ensures that all remaining results are fetched before closing the cursor
        # This is required to avoid the "Unread result found" error
            while cursor.nextset():
                pass
            cursor.close()
            conn.close()

    def load_teacher_panel(self):
        # Functionality to load teacher panel
        self.role_selection_panel.pack_forget()  # Hide role selection
        self.teacher_panel = ttk.Frame(self.master, padding="30 30 30 30", style='TFrame')
        self.teacher_panel.pack(expand=True)



        ttk.Label(self.teacher_panel, text="Select Teacher:", style='TLabel').pack(pady=5)
        self.teacher_var = tk.StringVar()
        self.teacher_dropdown = ttk.Combobox(self.teacher_panel, textvariable=self.teacher_var, state='readonly')
        self.teacher_dropdown.pack(pady=5)
        self.teacher_dropdown['values'] = self.get_teachers_list()  # Assume this method exists and returns a list of teacher names
        self.teacher_dropdown.bind('<<ComboboxSelected>>', self.on_teacher_selected)
        ttk.Button(self.teacher_panel, text="Go Back", command=self.show_role_selection_panel, style='TButton').pack(pady=10)

    def on_teacher_selected(self, event=None):
        teacher_name = self.teacher_var.get()
        teacher_email = self.get_teacher_email(teacher_name)
        if teacher_email:
            self.selected_teacher_email = teacher_email
            self.recognize_attendance()
            self.send_email()
        else:
            messagebox.showwarning('Warning', 'Could not find email for selected teacher.')
            

    def proceed_with_selected_teacher(self):
    # Assuming 'load_admin_panel' sets up the Admin panel view
        self.load_admin_panel()
    # Start recognizing attendance automatically
        self.recognize_attendance()




    def check_camera(self):
        self.camer()

    def camer(self):
        # Camera check function, now integrated with the GUI
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            messagebox.showerror("Error", "Could not open the camera. Please check your camera settings.", parent=self.master)
            return

        while True:
            ret, img = cap.read()
            if not ret:
                break
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.3, 5, minSize=(30, 30))
            for (x, y, w, h) in faces:
                cv2.rectangle(img, (x, y), (x+w, y+h), (10, 159, 255), 2)
            cv2.imshow('Webcam Check', img)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        cap.release()
        cv2.destroyAllWindows()

    def capture_faces(self):
        CaptureFacesGUI(self.master)

    def train_images(self):
        # Run training in a separate thread to prevent GUI freezing
        Thread(target=self._train_images_thread).start()
        
    def _train_images_thread(self):
        try:
            TrainImages()
            messagebox.showinfo("Training Complete", "All images have been trained successfully.", parent=self.master)
        except Exception as e:
            messagebox.showerror("Training Error", str(e), parent=self.master)
    
    def recognize_attendance(self):
        try:
            recognize_attendence()
            messagebox.showinfo("Success", "Attendance successfully recognized.")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {e}")

    def send_email(self):
        try:
            send_attendance_email(self)
            messagebox.showinfo("Email Sent", "Attendance report has been emailed successfully.")
        except Exception as e:
            messagebox.showerror("Email Failed", str(e))
    
    def quit_application(self):
        # Function to quit the application
        self.master.quit()

    def delete_student_information(self):
        # Prompt for Student ID
        student_id = simpledialog.askstring("Delete Student", "Enter the student's ID:", parent=self.master)
        if student_id is None:
            return  # Cancel was pressed

        # Remove student details from CSV
        self.update_student_details_csv(student_id)

        # Remove student images
        self.remove_student_images(student_id)

        messagebox.showinfo("Success", f"Information for student ID {student_id} deleted successfully.")

    def update_student_details_csv(self, student_id):
        student_details_path = "StudentDetails/StudentDetails.csv"
        try:
            # Read the CSV file into a DataFrame
            df = pd.read_csv(student_details_path)

            # Drop the student's data
            df = df[df['Id'] != int(student_id)]

            # Save the updated DataFrame back to CSV
            df.to_csv(student_details_path, index=False)

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred while updating the CSV file: {e}", parent=self.master)

    def remove_student_images(self, student_id):
        images_directory = "TrainingImage"
        try:
            print(f"Looking for images of student ID: {student_id}")  # Debug print
            deleted_count = 0
            for image_name in os.listdir(images_directory):
                # Split the filename to extract the ID part and compare it
                if image_name.split('.')[1] == student_id:
                    image_path = os.path.join(images_directory, image_name)
                    print(f"Deleting image: {image_path}")  # Debug print
                    os.remove(image_path)
                    deleted_count += 1

            print(f"Deleted {deleted_count} images for student ID {student_id}")  # Debug print
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred while deleting images: {e}", parent=self.master)
            print(f"An error occurred while deleting images: {e}")  # Debug print

    def show_registered_students(self):
        # Path to the CSV file containing student details
        student_details_path = "StudentDetails/StudentDetails.csv"
        try:
            # Read the CSV file into a DataFrame
            student_df = pd.read_csv(student_details_path)
        
            # Create a top-level window to display student details
            details_window = tk.Toplevel(self.master)
            details_window.title("Registered Students")
        
            # Create a Treeview widget to display the student details
            tree = ttk.Treeview(details_window, columns=('ID', 'Name'), show='headings')
            tree.heading('ID', text='ID')
            tree.heading('Name', text='Name')
        
            # Add student details to the Treeview
            for _, row in student_df.iterrows():
                tree.insert('', 'end', values=(row['Id'], row['Name']))
        
            # Pack the Treeview widget into the window
            tree.pack(expand=True, fill='both')
        
        except FileNotFoundError:
            messagebox.showerror("Error", "Student details file not found.", parent=self.master)
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred: {e}", parent=self.master)


 




# Capture Faces GUI (From previous instructions)
class CaptureFacesGUI:
    def __init__(self, master, student_id=None, add_images=False):
        self.window = tk.Toplevel(master)
        self.window.title("Capture Faces")
        self.add_images = add_images
        self.student_id = student_id

        # ID and Name input fields
        tk.Label(self.window, text="Enter Your ID:").grid(row=0, column=0)
        self.id_entry = tk.Entry(self.window)
        self.id_entry.grid(row=0, column=1)

        tk.Label(self.window, text="Enter Your Name:").grid(row=1, column=0)
        self.name_entry = tk.Entry(self.window)
        self.name_entry.grid(row=1, column=1)

        # If adding images, bypass the ID and name entry
        if add_images:
            self.id_entry = tk.Entry(self.window)
            self.id_entry.insert(0, student_id)
            self.id_entry.grid(row=0, column=1)
            self.name_entry = tk.Entry(self.window)
            self.name_entry.grid(row=1, column=1)
            self.capture_button = tk.Button(self.window, text="Add Images", command=self.add_images_for_student)
            self.capture_button.grid(row=2, columnspan=2)
        else:
            # ID and Name input fields
            tk.Label(self.window, text="Enter Your ID:").grid(row=0, column=0)
            self.id_entry = tk.Entry(self.window)
            self.id_entry.grid(row=0, column=1)

            tk.Label(self.window, text="Enter Your Name:").grid(row=1, column=0)
            self.name_entry = tk.Entry(self.window)
            self.name_entry.grid(row=1, column=1)


        # Capture button
        tk.Button(self.window, text="Capture", command=self.take_images).grid(row=2, columnspan=2)


    def take_images(self):
        Id = self.id_entry.get()
        name = self.name_entry.get()

        if is_number(Id) and name.isalpha():
            self._take_images(Id, name)
        else:
            messagebox.showerror("Input Error", "ID should be numeric and Name should be alphabetic.", parent=self.window)

    def _take_images(self, Id, name):
        # Adapted from the provided takeImages() function to work within the GUI
        cam = cv2.VideoCapture(0)
        harcascadePath = "haarcascade_frontalface_default.xml"
        detector = cv2.CascadeClassifier(cv2.data.haarcascades + harcascadePath)
        sampleNum = 0

        while True:
            ret, img = cam.read()
            if not ret:
                break
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = detector.detectMultiScale(gray, 1.3, 5, minSize=(30,30))
            for (x, y, w, h) in faces:
                cv2.rectangle(img, (x, y), (x+w, y+h), (10, 159, 255), 2)
                sampleNum += 1
                cv2.imwrite(f"TrainingImage/{name}.{Id}.{sampleNum}.jpg", gray[y:y+h, x:x+w])
                cv2.imshow('Capturing Faces', img)

            if cv2.waitKey(100) & 0xFF == ord('q') or sampleNum > 100:
                break

        cam.release()
        cv2.destroyAllWindows()
        messagebox.showinfo("Result", f"Images Saved for ID: {Id}, Name: {name}", parent=self.window)
        self.save_details(Id, name)

    def save_details(self, Id, name):
        # Ensure the directory exists
        os.makedirs("StudentDetails", exist_ok=True)
        file_path = "StudentDetails/StudentDetails.csv"
        file_exists = os.path.isfile(file_path)
        with open(file_path, 'a+', newline='') as csvFile:
            writer = csv.writer(csvFile)
            if not file_exists:
                writer.writerow(["Id", "Name"])
            writer.writerow([Id, name])

def getImagesAndLabels(path):
    imagePaths = [os.path.join(path, f) for f in os.listdir(path) if not f.startswith('.')]  # Skip hidden files
    faces = []
    Ids = []
    for imagePath in imagePaths:
        pilImage = Image.open(imagePath).convert('L')
        imageNp = np.array(pilImage, 'uint8')
        Id = int(os.path.split(imagePath)[-1].split(".")[1])
        faces.append(imageNp)
        Ids.append(Id)
    return faces, Ids

def TrainImages():
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    harcascadePath = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    detector = cv2.CascadeClassifier(harcascadePath)
    faces, Id = getImagesAndLabels("TrainingImage")
    recognizer.train(faces, np.array(Id))
    recognizer.save("TrainingImageLabel/Trainner.yml")
    # Optional visual counter effect for CLI, commented out for GUI integration
    # counter_img("TrainingImage")

def counter_img(path):
    imgcounter = 1
    imagePaths = [os.path.join(path, f) for f in os.listdir(path) if not f.startswith('.')]  # Skip hidden files
    for _ in imagePaths:
        print(f"{imgcounter} Images Trained", end="\r")
        time.sleep(0.008)  # Sleep removed for GUI integration, but left for reference
        imgcounter += 1

def send_attendance_email(self):
    if not hasattr(self, 'selected_teacher_email') or not self.selected_teacher_email:
        messagebox.showwarning("Warning", "No teacher email selected")
        return

    date = datetime.date.today().strftime("%B %d, %Y")
    files = [os.path.join('Attendance', f) for f in os.listdir('Attendance') if f.endswith('.csv')]
    if not files:
        raise FileNotFoundError("No attendance report found to send.")
    filename = max(files, key=os.path.getmtime)  # The latest file is the attendance report
    sub = f"Attendance Report for {date}"
    
    # Initialize Yagmail
    yag = yagmail.SMTP(user=config.SMTP_USER, password=config.SMTP_PASSWORD,
                       host=config.SMTP_HOST, port=config.SMTP_PORT, smtp_ssl=True)

    # Send the email
    yag.send(
        to=self.selected_teacher_email,  # Use the selected teacher's email
        subject=sub,
        contents="Here is the attendance report.",
        attachments=filename
    )
    print("Email Sent to:", self.selected_teacher_email)




def main():
    os.chdir(config.BASE_DIR)  # All data folders are relative to the project folder
    root = tk.Tk()
    app = MainAppGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
