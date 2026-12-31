<p align="center">
  <img src="docs/banner.png" alt="Smart Classroom System: face recognition attendance, emailed to the teacher">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/OpenCV-LBPH-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV LBPH">
  <img src="https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white" alt="MySQL">
  <img src="https://img.shields.io/badge/Arduino-Uno-00878F?style=for-the-badge&logo=arduino&logoColor=white" alt="Arduino Uno">
  <img src="https://img.shields.io/badge/React_Native-0.71-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" alt="React Native 0.71">
  <img src="https://img.shields.io/badge/License-MIT-10B981?style=for-the-badge" alt="MIT License">
</p>

<p align="center">
  A final year project that takes class attendance with a webcam and automates the classroom with motion sensors.<br>
  It recognises registered students, saves the attendance to a CSV file and emails it to the teacher.
</p>

<p align="center">
  <a href="#-screenshots">Screenshots</a> ·
  <a href="#%EF%B8%8F-how-it-works">How it works</a> ·
  <a href="#-classroom-automation">Classroom automation</a> ·
  <a href="#-setup">Setup</a> ·
  <a href="#-mobile-app">Mobile app</a> ·
  <a href="#-privacy">Privacy</a>
</p>

## 📸 Screenshots

<table>
  <tr>
    <td align="center" width="50%"><img src="docs/screen-start.png" alt="Start screen with Admin and Teacher buttons"><br><b>Start screen</b></td>
    <td align="center" width="50%"><img src="docs/screen-admin.png" alt="Admin panel with six buttons"><br><b>Admin panel</b></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/screen-teacher.png" alt="Teacher panel with a teacher selected"><br><b>Teacher panel</b></td>
    <td align="center"><img src="docs/screen-students.png" alt="Student management panel"><br><b>Student management</b></td>
  </tr>
</table>

<p align="center">
  <img src="docs/screen-registered.png" alt="List of registered students with sample names"><br>
  <b>Registered students</b> (sample names)
</p>

## ✨ Features

| | Feature | What it does |
|---|---|---|
| 🧑‍💼 | **Admin panel** | Register students, capture faces, train the model, check the camera, view or delete students |
| 👩‍🏫 | **Teacher panel** | Pick a teacher and attendance starts |
| 📧 | **Email report** | Sends the attendance file to the selected teacher |
| 🗄️ | **Teacher list** | Names and emails are stored in MySQL |
| 🏫 | **Classroom automation** | Motion sensors and an Arduino switch classroom devices on when there is movement, and off when there is none |
| 📱 | **Mobile app** | Interface prototype for controlling devices |

## ⚙️ How it works

**Registering a student**

```mermaid
flowchart TD
    A["👤 Enter ID and name"] --> B["📷 Capture about 100 face images"] --> C["🧠 Train the LBPH model"]
```

**Taking attendance**

```mermaid
flowchart TD
    A["📷 Find faces on the webcam"] --> B["🧠 Compare with the trained model"] --> C{"Known student?"}
    C -- Yes --> D["✅ Record once in the CSV file"] --> E["📧 Email to the teacher"]
    C -- No --> F["❔ Show as Unknown"]
```

Recognition runs for up to 10 minutes, or until you press `q`. The report is emailed when attendance is started from the teacher panel.

A report looks like this (sample data):

| Id | Name | Date | Time |
|---|---|---|---|
| 1001 | Ayesha | 2024-03-04 | 09:02:11 |
| 1002 | Bilal | 2024-03-04 | 09:02:37 |
| 1004 | Sana | 2024-03-04 | 09:04:05 |

## 🔧 Hardware

- 🖥️ A small Windows PC (this project used an old micro PC, not a Raspberry Pi)
- 📷 A webcam
- 🔌 An Arduino Uno, two PIR motion sensors and a relay module
- 💡 A light, used as the test device
- 🪵 A wooden kiosk that holds the screen and webcam, with an arm above for the light and its sensors

## 🏫 Classroom automation

When either sensor sees movement, the Arduino switches the relay on. After 5 seconds without movement, it switches it off again. It runs on the Arduino by itself, separately from the attendance program.

We tested it with a light because that was the easiest device to wire up. The Arduino only controls a relay, so the same code can switch other classroom devices too, such as fans.

```mermaid
flowchart TD
    P1["🚶 PIR sensor 1"] -- "OUT to D2" --> U["🔌 Arduino Uno"]
    P2["🚶 PIR sensor 2"] -- "OUT to D10" --> U
    U -- "D7 to IN" --> R["⚡ Relay module"] --> L["💡 Light<br/>(tested)"]
    R -.-> F["🌀 Fan or other<br/>devices"]
```

| Part | Arduino Uno pin |
|---|---|
| First PIR sensor, OUT | D2 |
| Second PIR sensor, OUT | D10 |
| Relay, IN | D7 |

To use it, open [`arduino/smart_classroom/smart_classroom.ino`](arduino/smart_classroom/smart_classroom.ino) in the Arduino IDE, choose **Arduino Uno** and upload. The Serial Monitor (9600 baud) shows each change. The messages say "Light" because that was the test device:

```
Setup complete, entering loop...
Motion detected by PIR 2! Light turned ON.
No motion detected for timeout period. Light turned OFF.
Motion detected by PIR 1! Light turned ON.
```

**To automate more of the room**

- Give each device its own relay, and connect every relay's IN to D7. They all switch together.
- Use relays rated for the device. Fans and motors need more than a small light.
- Raise `timeout` in the code for a real class, for example `600000` for 10 minutes, so nothing turns off while students sit still.

> [!NOTE]
> The original file was lost. The pins, timing and messages here are the original ones, and the main loop was rewritten to match them.

> [!WARNING]
> The device side of the relay carries mains voltage. Disconnect the power before touching it, and have an electrician do any permanent wiring.

## 🚀 Setup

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

> [!TIP]
> The first time, go to **Admin → Capture Faces**, then **Train Images**, before taking attendance.

## 📱 Mobile app

<p align="center">
  <img src="docs/mobile-app.png" alt="Preview of the Home, Add Device, Setting and Profile screens"><br>
  <sub>Preview drawn from the app's source code, not captured on a phone.</sub>
</p>

[`mobile-app`](mobile-app) is a React Native prototype of a device control app. It has Home, Add Device, Setting and Profile tabs, plus sign-in and sign-up screens.

> [!NOTE]
> It is only the interface for now. It isn't connected to the attendance program or to any hardware.

To run it on Android, set up the [React Native environment](https://reactnative.dev/docs/environment-setup), then:

```
cd mobile-app
npm install
npm run android
```

## 📁 Project structure

```
├── FRAS.py                  Main program and all its windows
├── Recognize.py             Face recognition and attendance
├── config.py                Reads your settings from config.ini
├── config.example.ini       Settings template
├── teachers.example.sql     Teacher list template
├── TrainingImage/           Captured faces (kept off GitHub)
├── TrainingImageLabel/      Trained model (kept off GitHub)
├── StudentDetails/          Student list (kept off GitHub)
├── Attendance/              Attendance reports (kept off GitHub)
├── arduino/smart_classroom/ Motion-based classroom automation
├── mobile-app/              React Native prototype
└── docs/                    Images for this page
```

## 🔒 Privacy

Face photos, student names, attendance records, the trained model and `config.ini` stay on your own PC. They are listed in `.gitignore`, so git does not upload them. Don't share a packaged `.exe` if student photos were bundled into it.

## 🙏 Credits

Based on [Face-Recognition-Attendance-System](https://github.com/kmhmubin/Face-Recognition-Attendance-System) by K.M.H. Mubin, used under the MIT License (see [`LICENSE`](LICENSE)). The Haar cascade file comes from [OpenCV](https://opencv.org/).
