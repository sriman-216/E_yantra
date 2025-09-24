#include <Arduino.h>

const int ledPin = 2; // Connect an LED to GPIO pin 2
const int RedledPin = 32;

unsigned long startTime;
unsigned long delayDuration = 10000; // Time in milliseconds (e.g., 10 seconds)
int node=0;

void specificFunction()
{
  // Your specific function code here
  digitalWrite(ledPin, HIGH);

  Serial.println("Specific function executed at a particular instant.");
}

void setup()
{
  pinMode(ledPin, OUTPUT);
  pinMode(RedledPin, OUTPUT);

  Serial.begin(115200);

  // Record the start time
  startTime = millis();
}

void loop()
{
  // Your main code goes here

  // Check if the specified time has passed since the start
  if (node == 0)
  {

    if (millis() - startTime >= delayDuration)
    {
      // Call your specific function
      specificFunction();

      // Reset the start time for the next execution
      startTime = millis();
      node=2;
    }
  }
  else
  {
    digitalWrite(RedledPin, HIGH);
  }

  // Continue with the rest of your loop code
}
