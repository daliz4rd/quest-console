#include <LiquidCrystal.h>

// RS, E, D4, D5, D6, D7
LiquidCrystal lcd(12, 11, 5, 4, 3, 2);

const int BUTTON_1 = 7;

long count = 0;
int lastLook = HIGH;

void setup() {
  pinMode(BUTTON_1, INPUT_PULLUP);
  lcd.begin(16, 2);
  lcd.print("Steps done:");
}

void loop() {
  int thisLook = digitalRead(BUTTON_1);

  // Count once, at the moment the button is let go.
  if (lastLook == LOW && thisLook == HIGH) {
    count = count + 1;
  }

  lastLook = thisLook;

  lcd.setCursor(0, 1);
  lcd.print(count);
}
