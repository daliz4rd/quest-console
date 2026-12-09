#include <LiquidCrystal.h>

// RS, E, D4, D5, D6, D7
LiquidCrystal lcd(12, 11, 5, 4, 3, 2);

const int BUTTON_1 = 7;
const int BLUE_BUTTON = 8;

void setup() {
  pinMode(BUTTON_1, INPUT_PULLUP);
  pinMode(BLUE_BUTTON, INPUT_PULLUP);
  lcd.begin(16, 2);
  lcd.print("Button 1:");
  lcd.setCursor(0, 1);
  lcd.print("Blue:");
}

void loop() {
  lcd.setCursor(10, 0);
  if (digitalRead(BUTTON_1) == LOW) {
    lcd.print("DOWN");
  } else {
    lcd.print("up  ");
  }

  lcd.setCursor(10, 1);
  if (digitalRead(BLUE_BUTTON) == LOW) {
    lcd.print("DOWN");
  } else {
    lcd.print("up  ");
  }
}
