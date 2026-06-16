#include <Arduino.h>
#include <LiquidCrystal.h>
#include <Wire.h>
const int RELAY_DOOR_PIN = 8; // Relay for door (AUTHORIZED)
const int RELAY_ELECTRIC_PIN = 9; // Relay for electric
const int buzzer = A0;
LiquidCrystal lcd(12, 11, 5, 4, 3, 2);
void setup()
{
    Serial.begin(115200);

    pinMode(RELAY_DOOR_PIN, OUTPUT);
    pinMode(RELAY_ELECTRIC_PIN, OUTPUT);
    digitalWrite(RELAY_DOOR_PIN, LOW);
    digitalWrite(RELAY_ELECTRIC_PIN, LOW);
    pinMode(buzzer, OUTPUT);

    // LCD startup
    lcd.begin(16, 2);
    lcd.clear();
    lcd.setCursor(0, 0);
    lcd.print("Security System");
    lcd.setCursor(0, 1);
    lcd.print("  Initializing  ");
    delay(2000);
    lcd.clear();
    lcd.setCursor(0, 0);
    lcd.print("  Waiting for  ");
    lcd.setCursor(0, 1);
    lcd.print("   Detection   ");
}
void buzzer_func()
{
    tone(buzzer, 1000);
    delay(1000);
    noTone(buzzer);
}

void loop()
{
    if (Serial.available()) {
        String msg = Serial.readStringUntil('\n');
        msg.trim();
        if (msg == "AUTHORIZED") {
            lcd.clear();
            lcd.setCursor(0, 0);
            lcd.print("  AUTHORIZED  ");
            lcd.setCursor(0, 1);
            lcd.print("     FACE     ");
            digitalWrite(RELAY_DOOR_PIN, HIGH);
            delay(5000);
            buzzer_func();
            digitalWrite(RELAY_DOOR_PIN, LOW);
            lcd.clear();
            lcd.setCursor(0, 0);
            lcd.print("  Waiting for  ");
            lcd.setCursor(0, 1);
            lcd.print("   Detection   ");
        }

        else if (msg == "UNAUTHORIZED") {
            lcd.clear();
            lcd.setCursor(0, 0);
            lcd.print("LOOK OUT WE");
            lcd.setCursor(0, 1);
            lcd.print("WILL ELECTRIC!");
            delay(2000);
            lcd.clear();
            lcd.setCursor(0, 0);
            lcd.print("  THE DOOR !!  ");
            delay(2000);
            digitalWrite(RELAY_ELECTRIC_PIN, HIGH);
            delay(3000);
            digitalWrite(RELAY_ELECTRIC_PIN, LOW);
            lcd.clear();
            lcd.setCursor(0, 0);
            lcd.print("  Waiting for  ");
            lcd.setCursor(0, 1);
            lcd.print("   Detection   ");
        }
    }
}
