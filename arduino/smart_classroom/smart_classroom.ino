/*
  Smart Classroom automation (Arduino Uno)

  Switches the classroom on when either motion sensor sees someone, and off
  again after 5 seconds without motion. It was tested with a light. Any device
  wired through a relay on the same signal is switched the same way.

  The original sketch file was lost. The pins, timeout, setup() and serial
  messages are taken from a video of it running. loop() was not visible in the
  video, so it is rewritten here to match the messages it printed.
*/

const int PIRPin1 = 2;  // First PIR sensor's OUT to D2
const int PIRPin2 = 10; // Second PIR sensor's OUT to D10
const int relayPin = 7; // Relay IN to D7

const unsigned long timeout = 5000; // Time to keep the light on after the last motion detected in milliseconds
unsigned long lastMotionTime = 0;   // Store the last time motion was detected
bool lightOn = false;

void setup() {
  pinMode(PIRPin1, INPUT);
  pinMode(PIRPin2, INPUT);
  pinMode(relayPin, OUTPUT);
  digitalWrite(relayPin, LOW); // Ensure the light is off initially
  Serial.begin(9600);          // Start serial communication for debugging
  Serial.println("Setup complete, entering loop...");
}

void loop() {
  bool motion1 = digitalRead(PIRPin1) == HIGH;
  bool motion2 = digitalRead(PIRPin2) == HIGH;

  if (motion1 || motion2) {
    lastMotionTime = millis();
    if (!lightOn) {
      digitalWrite(relayPin, HIGH);
      lightOn = true;
      Serial.println(motion1 ? "Motion detected by PIR 1! Light turned ON."
                             : "Motion detected by PIR 2! Light turned ON.");
    }
  } else if (lightOn && millis() - lastMotionTime >= timeout) {
    digitalWrite(relayPin, LOW);
    lightOn = false;
    Serial.println("No motion detected for timeout period. Light turned OFF.");
  }
}
