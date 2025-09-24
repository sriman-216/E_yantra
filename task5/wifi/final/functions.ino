#include <WiFi.h>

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
    if (!client.connect(host, port))
    {
        Serial.println("Connection to host failed");
        //    digitalWrite(buzzerPin, HIGH);
        //    digitalWrite(redLed, LOW);
        delay(200);
        return;
    }
    for (int i = 1; i <= 20; i++)
    {
        msg = client.readStringUntil('\n'); // Read the message through the socket until new line char(\n)
        client.print("Hello from ESP32!");  // Send an acknowledgement to host(laptop)
        counter = msg.toInt();
        Serial.println(counter);
        array[i] = counter;
        if (i == 20)
        {
            return;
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
    // gledOn();
    delay1();
    // gledOff();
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
        if (counter < 10)
        {
            node = 0;
        }
        else
        {
          startTime = millis();
            node = 3;
        }
    }
    //    Serial.print("moveman");
    moveLeft();
}
void rightTurn(int leftSensor2)
{
    if (leftSensor2)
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
    }
    moveRight();
}

void OnGreen()
{
    digitalWrite(ledPin, LOW);
    digitalWrite(GreenledPin, HIGH);
    digitalWrite(RedledPin, LOW);
}

void Onblue()
{
    digitalWrite(ledPin, HIGH);
    digitalWrite(GreenledPin, LOW);
    digitalWrite(RedledPin, LOW);
}

void OnRed()
{
    digitalWrite(ledPin, LOW);
    digitalWrite(GreenledPin, LOW);
    digitalWrite(RedledPin, HIGH);
}

// void getData()
// {

//     msg = client.readStringUntil('\n');
//     client.print("Hello from ESP32!");
//     counter = msg.toInt();
//     Serial.println(counter);
// }
