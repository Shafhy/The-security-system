## Hardware Requirements

To build and run this project, you will need the following hardware components:

### 1. Core Components
* **ESP32-CAM Development Board** (AI-Thinker module recommended with PSRAM).
* **OV2640 Camera Module** (typically included with the board).
* **2.4GHz Wi-Fi Antenna** (optional, but highly recommended for stable video streaming).

### 2. Programming & Flashing Setup
Because the ESP32-CAM lacks a built-in USB port, you need external hardware to upload code:
* **FTDI USB-to-TTL Serial Adapter** (3.3V/5V toggleable).
* **USB Cable** (to connect the FTDI adapter to your computer).
* **Female-to-Female Jumper Wires** (minimum of 4).
* **Jumper Cap or Wire** (to connect `GPIO 0` to `GND` for flashing mode).

### 3. Power Supply
* **Stable 5V Power Source** (minimum 1A to 2A). 
> ⚠️ **Note:** The ESP32-CAM draws high current spikes during Wi-Fi transmission and camera initialization. Powering it solely from a computer USB port or a poor 3.3V rail will cause brownout resets.

---
