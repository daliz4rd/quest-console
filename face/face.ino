// Quest console face.
// Shows what the brain (the Pi) tells it and reports button presses.
// It knows nothing about tasks.
//
// Notes are one line of text each, with parts separated by '|':
//   Brain -> face:  SHOW|<sprite>|<top line>|<bottom line>
//   Face -> brain:  BUTTON|white   or   BUTTON|blue
// Any note that isn't exactly the right shape is ignored.

#include <LiquidCrystal.h>

// RS, E, D4, D5, D6, D7
LiquidCrystal lcd(12, 11, 5, 4, 3, 2);

const int WHITE_BUTTON = 7;
const int BLUE_BUTTON = 8;

const int TEXT_COLUMN = 2;        // the sprite takes columns 0 and 1
const int TEXT_WIDTH = 14;        // 16 columns minus the sprite
const int MAX_NOTE_LENGTH = 64;   // longer notes are thrown away
const unsigned long FRAME_MS = 250;
const unsigned long DEBOUNCE_MS = 30;

// ---------- Sprites ----------
// Each sprite has two frames of four 5 x 8 tiles. 1 is a lit dot.

byte running[8][8] = {
  // Frame 1: top left, top right, bottom left, bottom right
  {B00000, B00000, B00000, B00001, B00001, B00001, B01111, B01011},
  {B00000, B00000, B10000, B11000, B11000, B10011, B00010, B11110},
  {B11011, B00011, B00011, B00011, B11010, B10110, B00000, B00000},
  {B10000, B10000, B10110, B11010, B00010, B00011, B00000, B00000},
  // Frame 2
  {B00000, B00000, B00000, B00001, B00001, B00001, B00011, B00111},
  {B00000, B00000, B10000, B11000, B11000, B10000, B10000, B11000},
  {B01011, B00011, B00011, B00011, B00011, B00011, B00000, B00000},
  {B10100, B10000, B10000, B11000, B01000, B10000, B00000, B00000}
};

String currentSprite = "";
int frame = 0;
unsigned long lastFrameTime = 0;

bool isKnownSprite(String name) {
  return name == "running";
}

void loadSprite(String name) {
  if (name == currentSprite) {
    return;
  }
  for (int slot = 0; slot < 8; slot++) {
    lcd.createChar(slot, running[slot]);
  }
  currentSprite = name;
}

void drawFrame() {
  int firstSlot = frame * 4;
  lcd.setCursor(0, 0);
  lcd.write(byte(firstSlot));
  lcd.write(byte(firstSlot + 1));
  lcd.setCursor(0, 1);
  lcd.write(byte(firstSlot + 2));
  lcd.write(byte(firstSlot + 3));
}

void animate() {
  if (millis() - lastFrameTime >= FRAME_MS) {
    lastFrameTime = millis();
    frame = 1 - frame;
    drawFrame();
  }
}

// ---------- Showing text ----------

// Prints the text, then spaces up to the full width,
// so no letters from the previous step are left behind.
void printLine(int row, String text) {
  lcd.setCursor(TEXT_COLUMN, row);
  lcd.print(text);
  for (int i = text.length(); i < TEXT_WIDTH; i++) {
    lcd.print(' ');
  }
}

// ---------- Reading notes from the brain ----------

String incoming = "";
bool tooLong = false;

void handleNote(String note) {
  note.trim();

  // Find the separators. A SHOW note has exactly 3 of them (4 parts).
  int bar1 = note.indexOf('|');
  int bar2 = note.indexOf('|', bar1 + 1);
  int bar3 = note.indexOf('|', bar2 + 1);
  int bar4 = note.indexOf('|', bar3 + 1);
  if (bar1 < 0 || bar2 < 0 || bar3 < 0 || bar4 >= 0) {
    return;
  }

  String kind = note.substring(0, bar1);
  String sprite = note.substring(bar1 + 1, bar2);
  String top = note.substring(bar2 + 1, bar3);
  String bottom = note.substring(bar3 + 1);

  if (kind != "SHOW") {
    return;
  }
  if (!isKnownSprite(sprite)) {
    return;
  }
  if (top.length() > TEXT_WIDTH || bottom.length() > TEXT_WIDTH) {
    return;
  }

  loadSprite(sprite);
  drawFrame();
  printLine(0, top);
  printLine(1, bottom);
}

void readNotes() {
  while (Serial.available() > 0) {
    char letter = Serial.read();
    if (letter == '\n') {
      if (!tooLong) {
        handleNote(incoming);
      }
      incoming = "";
      tooLong = false;
    } else if (incoming.length() < MAX_NOTE_LENGTH) {
      incoming += letter;
    } else {
      tooLong = true;
    }
  }
}

// ---------- Buttons ----------
// A press counts once, at the moment the button is let go.
// Changes that come within DEBOUNCE_MS of the last one are contact chatter and are ignored.

int whiteLastLook = HIGH;
int blueLastLook = HIGH;
unsigned long whiteLastChange = 0;
unsigned long blueLastChange = 0;

void checkButton(int pin, int &lastLook, unsigned long &lastChange, const char *name) {
  int thisLook = digitalRead(pin);
  if (thisLook != lastLook && millis() - lastChange >= DEBOUNCE_MS) {
    lastChange = millis();
    if (lastLook == LOW && thisLook == HIGH) {
      Serial.print("BUTTON|");
      Serial.println(name);
    }
    lastLook = thisLook;
  }
}

// ---------- Start and main loop ----------

void setup() {
  pinMode(WHITE_BUTTON, INPUT_PULLUP);
  pinMode(BLUE_BUTTON, INPUT_PULLUP);
  Serial.begin(9600);
  lcd.begin(16, 2);

  loadSprite("running");
  drawFrame();
  printLine(0, "Waiting for");
  printLine(1, "the brain");
}

void loop() {
  readNotes();
  checkButton(WHITE_BUTTON, whiteLastLook, whiteLastChange, "white");
  checkButton(BLUE_BUTTON, blueLastLook, blueLastChange, "blue");
  animate();
}
