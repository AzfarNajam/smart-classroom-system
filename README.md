# Smart Classroom System: Face Recognition Attendance

A final year project that takes class attendance with a webcam. It recognises registered students, saves the attendance to a CSV file and emails it to the teacher.

## Features

- **Admin panel:** register students, capture their faces, train the model, check the camera, and view or delete students
- **Teacher panel:** pick a teacher, take attendance, and the report is emailed to them automatically
- Teacher names and emails are stored in MySQL
- **Mobile app:** a React Native interface prototype in [`mobile-app`](mobile-app)

## Hardware

- A small Windows PC (this project used an old micro PC, not a Raspberry Pi)
- A webcam
- An Arduino was also part of the project. Its sketch is not in this repository yet.

## How it works

1. **Capture:** takes about 100 cropped greyscale face images per student, using OpenCV's Haar cascade to find the face.
2. **Train:** trains an LBPH face recogniser on those images.
3. **Recognise:** compares faces on camera with the trained model for up to 10 minutes, or until you press `q`. Each student is recorded once.
4. **Report:** saves `Attendance/Attendance_<date>_<time>.csv` and emails it to the selected teacher.

## Setup

You need Python 3 and a MySQL server. The original build used Python 3.10.

1. Install the packages:

   ```
   pip install -r requirements.txt
   ```

2. Copy `config.example.ini` to `config.ini` and fill in your own passwords and mail server.
3. Copy `teachers.example.sql` to `teacher_emails.sql`, put in your teachers, and run it in MySQL.
4. Start the program:

   ```
   python FRAS.py
   ```

   On Windows you can also double-click `FRMS.bat`.

The first time, go to **Admin → Capture Faces**, then **Train Images**, before taking attendance.

## Mobile app

`mobile-app` is a React Native 0.71 prototype of a device control app. It has Home, Add Device, Setting and Profile tabs, plus sign-in and sign-up screens. It is only the interface for now: it isn't connected to the attendance program or to any hardware.

To run it on Android, set up the [React Native environment](https://reactnative.dev/docs/environment-setup), then:

```
cd mobile-app
npm install
npm run android
```

## Privacy

Face photos, student names, attendance records, the trained model and `config.ini` stay on your own PC. They are listed in `.gitignore`, so git does not upload them. Don't share a packaged `.exe` if student photos were bundled into it.

## Credits

Based on [Face-Recognition-Attendance-System](https://github.com/kmhmubin/Face-Recognition-Attendance-System) by K.M.H. Mubin, used under the MIT License (see `LICENSE`). The Haar cascade file comes from [OpenCV](https://opencv.org/).
