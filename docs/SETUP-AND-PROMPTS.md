# Desktop Wizard: Build, Install, and Customize

This guide covers the **4.2 public beta**. We built it as a USB-powered desk buddy with animated eyes, touch gestures, dice, an eclipse timer, moon and star displays, and a clock. AI helped us design and write the software; the finished Wizard runs offline on the ESP32. No phone app, API key, chatbot, or battery is required. The public firmware plays electronic chimes rather than spoken lines. The newer Arcade preview is a separate Mac build and is not part of this release.

## 1. Get the parts and files

- **Board:** Waveshare **ESP32-S3-Touch-AMOLED-1.75-G (GPS), SKU 31264**, 466 × 466 display. Do not substitute the 1.75C.
- **Cable:** USB-C **data** cable for installation. A slim connector is easiest to fit through the bottom of the case.
- **Optional sound:** The matching kit’s 8 Ω, 2 W speaker. Disconnect power before connecting it.
- **Download:** On this repository’s Releases page, open `v4.2.0-beta.1` and download **Desktop-Wizard-Public-Beta.zip** under Assets, not GitHub’s auto-generated source ZIP. Extract the full package. The included `Desktop-Wizard-Buy-Build-Install.pdf` has illustrated setup and recovery guidance.

## 2. Install the stock Wizard

You do not need to compile anything. In Terminal or PowerShell, open the extracted folder that contains `Install-Wizard.py`. Use Python 3.11 or 3.12 and a virtual environment so the flasher dependencies stay separate from your other projects.

**macOS**
```sh
python3 -m venv .venv
./.venv/bin/python -m pip install "esptool==4.14.0"
./.venv/bin/python Install-Wizard.py --check
./.venv/bin/python Install-Wizard.py --list
```

**Windows (PowerShell)**
```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install "esptool==4.14.0"
.\.venv\Scripts\python.exe Install-Wizard.py --check
.\.venv\Scripts\python.exe Install-Wizard.py --list
```

1. `--check` verifies the three matching firmware files. Stop if a checksum fails; extract a fresh release instead of mixing files.
2. Plug in the board, then run `--list` again. Compare the lists to find the new serial port. Use the exact name it reports, such as a `/dev/cu.*` port on Mac or a `COM` port on Windows. If nothing appears, try a known data cable and a direct USB port.
3. Reuse the same Python command with `Install-Wizard.py --port YOUR_PORT`, replacing `YOUR_PORT` with the detected port. Confirm the board and port, then type `FLASH` at the installer prompt. This replaces the software on the board. If the connection is unstable, try `--baud 115200`; if it never connects, follow the manufacturer’s BOOT-mode instructions in the PDF. Do not erase the entire chip for a normal install.
4. Test before putting the board in the case. Hold it with USB-C down, tap the physical top when prompted, adjust the angle, and save. You can also swipe up and choose **Align screen**. Tap for dice, swipe left for the timer, and draw a closed circle or star and lift your finger to trigger a spell. Power-cycle and check that the alignment stays put.

## 3. Print and assemble

The release includes `hardware/Elder-Stargazer-Interior-Rev-C-Top-Clip-X2D.3mf`. Open it in Bambu Studio, select your printer and filament, and keep the model at its original scale. Check the board and cable clearance before committing to the full print. With power disconnected and USB-C pointing down, tuck the board rim under the upper clip, ease it into the side clips, route the cable through the bottom, and close the rear cover. Never press on the glass or force a clip. The public beta passed desktop and slicer checks; the public binary and Rev C fit still need physical verification.

## 4. Use these prompts to make it your own

Open the unpacked source in your coding assistant. Use one prompt at a time. Keep a clean copy of the stock release, work on a separate branch or copy, and review the changed files before installing anything. On macOS, the release README gives the simulator command `python3 Simulator/preview.py` (requires Python 3 and Apple Command Line Tools). For a firmware build, use ESP-IDF **5.5.1** and run `idf.py build` from `Firmware/` in an activated ESP-IDF shell. The stock installer is for the stock images; use the build’s own instructions and matching artifacts for a custom firmware build.

### Prompt 1: Map the project before making changes

```text
Read the Desktop Wizard release README and inspect the firmware, simulator, and tests. Identify the files that handle the face, touch gestures, alignment, audio, and menus. Explain how one tap goes from hardware input to a visible response. Tell me how to run the simulator and tests from this checkout. Separate what you inspected from what still needs testing. Do not edit, flash, or publish anything yet.
```

### Prompt 2: Give the Wizard a new reaction

```text
Add a playful reaction when I finish drawing a star: a brief eye sparkle and an original electronic chime. Use the existing gesture event and update the simulator and firmware together. Keep the main eyes the same size and respect mute and volume. Do not change other gestures, USB-C-down alignment, or idle-clock behavior. Keep it offline. Show me how to trigger it and run the relevant tests. Do not flash the board.
```

### Prompt 3: Make a game with a real score

```text
Prototype an optional Star Catch game in the simulator first. Each star caught should add one point to a visible running total. A missed star should not reset the score. Give the game a clear start, finish, and replay, plus a way back to the Wizard. Check that the controls fit a round 466 × 466 screen and do not interfere with existing gestures. Test scoring, replay, and exit. Stop for review before porting it to the firmware.
```

### Prompt 4: Check the build before flashing

```text
Review the diff and build for ESP32-S3 with ESP-IDF 5.5.1. List the exact tests you ran and their results. Confirm that the stock gestures, mute, and screen alignment still work in the simulator where testable. Give me a short bench checklist for boot, touch, audio, USB power, and alignment after a power cycle. Do not claim the hardware passed unless it was physically tested. Do not flash, erase, or publish anything.
```
