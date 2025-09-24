// Motor pin connections
#define in1 16
#define in2 4
#define in3 2
#define in4 15
// IR sensor pins
#define irLeftPin 18
#define irLeftTurn 26
#define irRightPin 19
#define irRightTurn 25

// P-control constants
#define Kp 10  // Adjust this value based on experimentation

void setup() {
  // Motor pins as output
  pinMode(in1, OUTPUT);
  pinMode(in2, OUTPUT);
  pinMode(in3, OUTPUT);
  pinMode(in4, OUTPUT);
  // Sensor pins as input
  pinMode(irLeftPin, INPUT);
  pinMode(irRightPin, INPUT);
  // Keeping all motors off initially
  stopMotor();
}

void moveForward(int leftSpeed, int rightSpeed) {
  // Move forward with different speeds for left and right motors
  ledcWrite(0, leftSpeed);  // Use ledcWrite() for ESP32
  digitalWrite(in2, LOW);
  ledcWrite(1, rightSpeed);  // Use ledcWrite() for ESP32
  digitalWrite(in4, LOW);
}

void stopMotor() {
  // Stop
  digitalWrite(in1, LOW);
  digitalWrite(in2, LOW);
  digitalWrite(in3, LOW);
  digitalWrite(in4, LOW);
}
void LeftTurn(){
  int leftSensor = digitalRead(irLeftTurn);
  while (!shouldTurnLeft()) {
    leftSensor = digitalRead(irLeftTurn);
    // Perform other tasks or checks if needed
  }
      digitalWrite(in1, HIGH);
      digitalWrite(in2, LOW);
      digitalWrite(in3, LOW);
      digitalWrite(in4, LOW);  
      delay(1000);
}
void loop() {
  // Read IR sensor values
  int leftSensor = digitalRead(irLeftPin);
  int rightSensor = digitalRead(irRightPin);

  // Adjust motor speeds based on sensor readings
  if (leftSensor && rightSensor) {
    // Both sensors see the line, move forward
      LeftTurn(); 
  } else if (leftSensor) {
      digitalWrite(in1, HIGH);
      digitalWrite(in2, LOW);
      digitalWrite(in3, LOW);
      digitalWrite(in4, LOW);  
    // Only left sensor sees the line, adjust right motor
  } else if (rightSensor) {
      digitalWrite(in1, LOW);
      digitalWrite(in2, LOW);
      digitalWrite(in3, HIGH);
      digitalWrite(in4, LOW);  
    // Only right sensor sees the line, adjust left motor
  } else {
    // No sensors see the line, stop
      digitalWrite(in1, HIGH);
      digitalWrite(in2, LOW);
      digitalWrite(in3, HIGH);
      digitalWrite(in4, LOW);
  }
}
