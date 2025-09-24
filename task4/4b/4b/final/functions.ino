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