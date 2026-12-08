#include <LiquidCrystal.h>

// RS, E, D4, D5, D6, D7
LiquidCrystal lcd(12, 11, 5, 4, 3, 2);

// One character is drawn across four tiles of 5 x 8 dots.
// In each row, 1 is a lit dot and 0 is an unlit dot.

byte topLeft[8] = {
  B00000,
  B00000,
  B00000,
  B00001,
  B00001,
  B00001,
  B01111,
  B01011
};

byte topRight[8] = {
  B00000,
  B00000,
  B10000,
  B11000,
  B11000,
  B10011,
  B00010,
  B11110
};

byte bottomLeft[8] = {
  B11011,
  B00011,
  B00011,
  B00011,
  B11010,
  B10110,
  B00000,
  B00000
};

byte bottomRight[8] = {
  B10000,
  B10000,
  B10110,
  B11010,
  B00010,
  B00011,
  B00000,
  B00000
};

void setup() {
  lcd.begin(16, 2);

  lcd.createChar(0, topLeft);
  lcd.createChar(1, topRight);
  lcd.createChar(2, bottomLeft);
  lcd.createChar(3, bottomRight);

  lcd.setCursor(0, 0);
  lcd.write(byte(0));
  lcd.write(byte(1));
  lcd.setCursor(0, 1);
  lcd.write(byte(2));
  lcd.write(byte(3));

  lcd.setCursor(2, 0);
  lcd.print("Open the");
  lcd.setCursor(2, 1);
  lcd.print("laptop");
}

void loop() {
}
