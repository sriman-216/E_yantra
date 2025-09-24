// Motor pin connections
// #include <WiFi.h>
#include <Arduino.h>
#include <WiFi.h>

// WiFi credentials
const char *ssid = "sriman";         // Enter your wifi hotspot ssid
const char *password = "5082132004"; // Enter your wifi hotspot password
const uint16_t port = 8002;
const char *host = "192.168.213.176";

char incomingPacket[80];

WiFiClient client;

String msg = "0";
int counter = 0;


int node = 0;
int in = 2;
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
    WiFi.begin(ssid, password);

        while (WiFi.status() != WL_CONNECTED)
        {
            delay(500);
            Serial.println("...");
        }

    Serial.print("WiFi connected with IP: ");
    Serial.println(WiFi.localIP());
  insertValues();
//    OnRed();
//    delay(3000);
//    insertValues();
    counter=0;
            Serial.println("\n");
    for (int i = 1; i <= 20; i++)
    {
        
        Serial.println(array[i]);
        
    }
    rledOff();
    buzzerBeep();
}

void Node()
{

    moveForward();
    delay(200);
    // delay(2000);
//    buzzerBeep();
    
    counter = array[in];
    in = (in + 1) % 22;
    node = 1;
}


void setDelay()
{
    int k = counter / 10;
    if (counter == 62)
    {
        delayDuration = 1400;
    }
    else if (counter == 63)
    {
        delayDuration = 700;
    }
    else if (k == 1)
    {
        delayDuration = 1400;
    }
    else if (counter == 22)
    {
        delayDuration = 2500;
    }
    else if (counter == 21)
    {
        delayDuration = 2100;
    }
    else if (counter == 23)
    {
        delayDuration = 2100;
    }
    else if (k == 3)
    {
      if(counter==31)
      {
        delayDuration = 2200;
      }
      else
      {
        delayDuration = 2500;
      }
        
    }
    else if (k == 4)
    {
        delayDuration = 1300;
    }
    else if (counter == 52)
    {
        delayDuration = 3900;
    }
    else if (counter == 51)
    {
        delayDuration = 3500;
    }
}

void loop()
{
    int leftSensor2 = digitalRead(irLeftPin2);
    int rightSensor2 = digitalRead(irRightPin2);
    int leftSensor1 = digitalRead(irLeftPin1);
    int rightSensor1 = digitalRead(irRightPin1);

    if (node == 0)
    {
//        OnGreen();
        if (leftSensor2 && rightSensor2)
        {
//          gledOff();
            Node();
        }
        else if (leftSensor2 || leftSensor1)
        {
            moveRight();
//            OnRed();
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
        // OnRed();
        if (counter % 10 == 3)
        {
            leftTurn(rightSensor2);
            OnRed();
        }
        else if (counter % 10 == 2)
        {
            if (counter < 10)
            {
                node = 0;
            }
            else
            {
                startTime = millis();
                node = 3;
            }
            flag = 1;
//            OnRed();
        }
        else if (counter % 10 == 1)
        {
            rightTurn(leftSensor2);
//            OnRed();
        }
        else
        {
//          OnRed();
        }
    }
    else if (node == 3)
    {
        setDelay();
        
        if (millis() - startTime >= delayDuration)
        {
          if(counter/10==6)
          {
            node = 4;
          }
          else
          {
            stopMotor();
            buzzerBeep();
            node=0;
          }
        }
        else
        {
            if (leftSensor2 && rightSensor2)
        {
           node=4;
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
    }
    else if (node == 4)
    {
        stopMotor();
        buzzerBeepfinal();
        node = 5;
    }
    else
    {
    }
}
