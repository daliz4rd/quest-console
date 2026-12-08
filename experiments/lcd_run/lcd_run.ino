#include <LiquidCrystal.h>

// RS, E, D4, D5, D6, D7
LiquidCrystal lcd(12, 11, 5, 4, 3, 2);

// The running man has two frames. Each frame is four tiles of 5 x 8 dots.
// In each row, 1 is a lit dot and 0 is an unlit dot.

// Frame 1: stride
byte f1TopLeft[8] = {
  B00000,
  B00000,
  B00000,
  B00001,
  B00001,
  B00001,
  B01111,
  B01011
};

byte f1TopRight[8] = {
  B00000,
  B00000,
  B10000,
  B11000,
  B11000,
  B10011,
  B00010,
  B11110
};

byte f1BottomLeft[8] = {
  B11011,
  B00011,
  B00011,
  B00011,
  B11010,
  B10110,
  B00000,
  B00000
};

byte f1BottomRight[8] = {
  B10000,
  B10000,
  B10110,
  B11010,
  B00010,
  B00011,
  B00000,
  B00000
};

// Frame 2: legs passing under the body
byte f2TopLeft[8] = {
  B00000,
  B00000,
  B00000,
  B00001,
  B00001,
  B00001,
  B00011,
  B00111
};

byte f2TopRight[8] = {
  B00000,
  B00000,
  B10000,
  B11000,
  B11000,
  B10000,
  B10000,
  B11000
};

byte f2BottomLeft[8] = {
  B01011,
  B00011,
  B00011,
  B00011,
  B00011,
  B00011,
  B00000,
  B00000
};

byte f2BottomRight[8] = {
  B10100,
  B10000,
  B10000,
  B11000,
  B01000,
  B10000,
  B00000,
  B00000
};

// Draws one frame. firstSlot is 0 for frame 1 and 4 for frame 2.
void drawMan(int firstSlot) {
  lcd.setCursor(0, 0);
  lcd.write(byte(firstSlot));
  lcd.write(byte(firstSlot + 1));
  lcd.setCursor(0, 1);
  lcd.write(byte(firstSlot + 2));
  lcd.write(byte(firstSlot + 3));
}

void setup() {
  lcd.begin(16, 2);

  lcd.createChar(0, f1TopLeft);
  lcd.createChar(1, f1TopRight);
  lcd.createChar(2, f1BottomLeft);
  lcd.createChar(3, f1BottomRight);
  lcd.createChar(4, f2TopLeft);
  lcd.createChar(5, f2TopRight);
  lcd.createChar(6, f2BottomLeft);
  lcd.createChar(7, f2BottomRight);

  lcd.setCursor(2, 0);
  lcd.print("Open the");
  lcd.setCursor(2, 1);
  lcd.print("laptop");
}

void loop() {
  drawMan(0);
  delay(250);
  drawMan(4);
  delay(250);
}
