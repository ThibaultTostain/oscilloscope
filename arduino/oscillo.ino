// Set constant and pins
const int communicationSpeed = 115200; // Default for high speed 115200
const int analogPin1 = A0;
const int analogPin2 = A1;
const int analogPin3 = A2;
const int analogPin4 = A3;
const int analogPin5 = A4;
const int analogPin6 = A5;

void setup() {
  // Start Serial communication
  Serial.begin(communicationSpeed);
}

void loop() {
  // Read the 6 analog signals 
  int val1 = analogRead(analogPin1);
  int val2 = analogRead(analogPin2);
  int val3 = analogRead(analogPin3);
  int val4 = analogRead(analogPin4);
  int val5 = analogRead(analogPin5);
  int val6 = analogRead(analogPin6);
  
  // Send the 6 values seperates by a coma
  Serial.print(val1);
  Serial.print(",");
  Serial.print(val2);
  Serial.print(",");
  Serial.print(val3);
  Serial.print(",");
  Serial.print(val4);
  Serial.print(",");
  Serial.print(val5);
  Serial.print(",");
  Serial.println(val6);
  
  delay(5); // Add delay to avoid overcharge the pc
}