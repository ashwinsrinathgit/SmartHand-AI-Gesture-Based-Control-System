// -------------------- PIN SETUP -------------------- //
const int ledPin = 13;   // Built-in LED (Lock/Unlock indicator)

// Optional: Individual LEDs for fingers
const int thumbLED  = 2;
const int indexLED  = 3;
const int middleLED = 4;
const int ringLED   = 5;
const int pinkyLED  = 6;

// -------------------- SETUP -------------------- //
void setup() {
  Serial.begin(9600);

  pinMode(ledPin, OUTPUT);

  pinMode(thumbLED, OUTPUT);
  pinMode(indexLED, OUTPUT);
  pinMode(middleLED, OUTPUT);
  pinMode(ringLED, OUTPUT);
  pinMode(pinkyLED, OUTPUT);

  // Initially OFF
  digitalWrite(ledPin, LOW);
}

// -------------------- MAIN LOOP -------------------- //
void loop() {

  if (Serial.available()) {
    String data = Serial.readStringUntil('\n');
    data.trim();

    // ---------------- LOCK / UNLOCK ---------------- //
    if (data == "U") {
      digitalWrite(ledPin, HIGH);  // Unlock
    } 
    else if (data == "L") {
      digitalWrite(ledPin, LOW);   // Lock

      // Turn OFF all finger LEDs
      allOff();
    }

    // ---------------- FINGER CONTROL ---------------- //
    // Example input: "10101"
    if (data.length() == 5) {
      digitalWrite(thumbLED,  data[0] == '1' ? HIGH : LOW);
      digitalWrite(indexLED,  data[1] == '1' ? HIGH : LOW);
      digitalWrite(middleLED, data[2] == '1' ? HIGH : LOW);
      digitalWrite(ringLED,   data[3] == '1' ? HIGH : LOW);
      digitalWrite(pinkyLED,  data[4] == '1' ? HIGH : LOW);
    }
  }
}

// -------------------- HELPER FUNCTION -------------------- //
void allOff() {
  digitalWrite(thumbLED, LOW);
  digitalWrite(indexLED, LOW);
  digitalWrite(middleLED, LOW);
  digitalWrite(ringLED, LOW);
  digitalWrite(pinkyLED, LOW);
}