
#include <Arduino.h>


String msg = "0";
int counter = 2;

int node = 0;
int in = 1;
int flag = 1;
int lastNode = 0;

const int in2 = 16;
const int in1 = 4;
const int in3 = 17;
const int in4 = 15;
const int ledPin = 2;

const int RedledPin = 32;
const int GreenledPin = 33;

const int irLeftPin1 = 26;
const int irRightPin1 = 25;
const int irLeftPin2 = 19;
const int irRightPin2 = 18;
const int irmiddlePin = 12;
unsigned long startTime;
unsigned long delayDuration = 1400; // Time in milliseconds (e.g., 10 seconds)
const int buzzerPin = 21;

int array[22];

void delay1()
{
    delay(1000);
}
void delay5()
{
    delay(5000);
}

void insertValues()
{
    for (int i = 1; i < 22; i++)
    {
        if (i == 3 || i == 5 || i == 6 || i == 8)
        {
            array[i] = 1;
        }
        else if (i == 4 || i == 10)
        {
            array[i] = 3;
        }
        else if (i == 11 )
        {
            array[i] = 0;
        }
        else
        {
            array[i] = 2;
        }
    }
}

void rledOn()
{
    digitalWrite(RedledPin, HIGH);
}
void rledOff()
{
    digitalWrite(RedledPin, LOW);
}

void gledOn()
{
    digitalWrite(GreenledPin, HIGH);
}
void gledOff()
{
    digitalWrite(GreenledPin, LOW);
}

void buzzerBeep()
{
    digitalWrite(buzzerPin, LOW);
    gledOn();    
    delay1();
    gledOff();
    digitalWrite(buzzerPin, HIGH);
}
void buzzerBeepfinal()
{
    digitalWrite(buzzerPin, LOW);
    delay5();
    digitalWrite(buzzerPin, HIGH);
}

void moveForward()
{
    digitalWrite(in1, HIGH);
    digitalWrite(in2, LOW);
    digitalWrite(in3, HIGH);
    digitalWrite(in4, LOW);
}
void stopMotor()
{
    digitalWrite(in1, LOW);
    digitalWrite(in2, LOW);
    digitalWrite(in3, LOW);
    digitalWrite(in4, LOW);
}
void moveLeft()
{
    digitalWrite(in1, LOW);
    digitalWrite(in2, LOW);
    digitalWrite(in3, HIGH);
    digitalWrite(in4, LOW);
}
void moveRight()
{
    digitalWrite(in1, HIGH);
    digitalWrite(in2, LOW);
    digitalWrite(in3, LOW);
    digitalWrite(in4, LOW);
}

void leftTurn(int rightSensor2)
{
    if (rightSensor2)
    {
        node = 0;
    }
    moveLeft();
}
void rightTurn(int leftSensor2)
{
    if (leftSensor2)
    {
        node = 0;
    }
    moveRight();
}

void OnGreen()
{
    digitalWrite(ledPin, LOW);
    digitalWrite(GreenledPin, HIGH);
    digitalWrite(RedledPin, LOW);
}
void OnRed()
{
    digitalWrite(ledPin, LOW);
    digitalWrite(GreenledPin, LOW);
    digitalWrite(RedledPin, HIGH);
}

void Node()
{

    moveForward();
    delay(200);
    stopMotor();
    buzzerBeep();
    counter = array[in];
    in = (in + 1) % 22;
    node = 1;
}

void setup()
{
    Serial.begin(115200);
    pinMode(in1, OUTPUT);
    pinMode(in2, OUTPUT);
    pinMode(in3, OUTPUT);
    pinMode(in4, OUTPUT);

    pinMode(buzzerPin, OUTPUT);
    pinMode(RedledPin, OUTPUT);
    pinMode(ledPin, OUTPUT);
    pinMode(GreenledPin, OUTPUT);

    pinMode(irLeftPin2, INPUT);
    pinMode(irRightPin2, INPUT);
    pinMode(irLeftPin1, INPUT);
    pinMode(irRightPin1, INPUT);

    digitalWrite(buzzerPin, HIGH);

    OnRed();
    delay(3000);
    insertValues();
    rledOff();
    buzzerBeep();
}

void loop()
{
    int leftSensor2 = digitalRead(irLeftPin2);
    int rightSensor2 = digitalRead(irRightPin2);
    int leftSensor1 = digitalRead(irLeftPin1);
    int rightSensor1 = digitalRead(irRightPin1);
    int middleSensor = digitalRead(irmiddlePin);

    if (node == 0)
    {
        if (leftSensor2 && rightSensor2)
        {
            Node();
        }
        else if (leftSensor2 || leftSensor1)
        {
            moveRight();
        }
        else if (rightSensor2 || rightSensor1)
        {
            moveLeft();
        }
        else
        {
            moveForward();
        }
    }
    else if (node == 1)
    {
        if (counter == 3)
        {
            leftTurn(rightSensor2);
        }
        else if (counter == 2)
        {
            node = 0;
            flag = 1;
        }
        else if (counter == 1)
        {
            rightTurn(leftSensor2);
        }
        else
        {
            startTime = millis();
            node = 3;
        }
    }
    else if (node == 3)
    {
        if (millis() - startTime >= delayDuration)
        {
            node = 4;
        }
        else
        {
            if (leftSensor2)
            {
                moveRight();
            }
            else if (rightSensor2)
            {
                moveLeft();
            }
            else
            {
                moveForward();
            }
        }
    }
    else if (node == 4)
    {
        stopMotor();
        OnRed();
        buzzerBeepfinal();
        node = 5;
    }
    else
    {
    }
}
