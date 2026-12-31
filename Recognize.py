import datetime
import os
import time

import cv2
import pandas as pd

def recognize_attendence():
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.read("./TrainingImageLabel/Trainner.yml")
    harcascadePath = "haarcascade_frontalface_default.xml"
    faceCascade = cv2.CascadeClassifier(harcascadePath)
    df = pd.read_csv("StudentDetails" + os.sep + "StudentDetails.csv")
    font = cv2.FONT_HERSHEY_SIMPLEX
    col_names = ['Id', 'Name', 'Date', 'Time']
    attendance = pd.DataFrame(columns=col_names)

    # Initialize and start realtime video capture
    cam = cv2.VideoCapture(0)
    cam.set(3, 640)  # set video width
    cam.set(4, 480)  # set video height
    minW = 0.1 * cam.get(3)
    minH = 0.1 * cam.get(4)

    start_time = time.time()  # Record the start time
    duration = 600  # Set the duration for 10 minutes

    while time.time() - start_time < duration:
        ret, im = cam.read()
        if not ret:
            print("Failed to grab frame")
            break
        gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
        faces = faceCascade.detectMultiScale(gray, 1.2, 5, minSize=(int(minW), int(minH)), flags=cv2.CASCADE_SCALE_IMAGE)

        for (x, y, w, h) in faces:
            cv2.rectangle(im, (x, y), (x+w, y+h), (10, 159, 255), 2)
            Id, conf = recognizer.predict(gray[y:y+h, x:x+w])

            # Check if confidence is less than 60
            # Unknown faces will be labelled as 'Unknown'
            if conf <= 50:
                aa = df.loc[df['Id'] == Id]['Name'].values
                tt = str(Id) + "-" + aa[0] if len(aa) > 0 else "Unknown"
                # Only record attendance if name is known
                if tt != "Unknown":
                    attendance.loc[len(attendance)] = [Id, aa[0], datetime.date.today().strftime('%Y-%m-%d'), time.strftime('%H:%M:%S')]
            else:
                tt = "Unknown"

            # Display the resulting frame with rectangle and name
            confstr = "  {0}%".format(round(100 - conf))
            cv2.putText(im, str(tt), (x+5, y-5), font, 1, (255, 255, 255), 2)
            cv2.putText(im, str(confstr), (x+5, y+h-5), font, 1, (255, 0, 0), 1)

        cv2.imshow('Attendance', im)
        if cv2.waitKey(1) == ord('q'):
            break

    # Save the attendance to a CSV file when the loop ends
    ts = time.time()
    date = datetime.datetime.fromtimestamp(ts).strftime('%Y-%m-%d')
    timeStamp = datetime.datetime.fromtimestamp(ts).strftime('%H:%M:%S')
    Hour, Minute, Second = timeStamp.split(":")
    fileName = "Attendance" + os.sep + "Attendance_" + date + "_" + Hour + "-" + Minute + "-" + Second + ".csv"
    attendance.drop_duplicates(subset=['Id'], keep='first', inplace=True)
    attendance.to_csv(fileName, index=False)
    print("Attendance Successful")
    cam.release()
    cv2.destroyAllWindows()
