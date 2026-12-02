# Desktop Wizard

**A tiny touch-reactive wizard you can print and run on an ESP32.** Built as a My AI Life project. Flick between dice, an eclipse timer, moon and star displays, and a quiet clock. Draw a star or circle to cast a spell. It runs offline on the board once installed.

<img src="docs/wizard-front.jpg" alt="A real blue printed Desktop Wizard with bright purple eyes" width="340"> <img src="docs/wizard-angle.jpg" alt="The printed wizard from an angle" width="320">

Photos show the original physical prototype, not a physical fit test of the Rev C clips or a hardware test of the public firmware.

## Build one

1. **Buy the exact Waveshare ESP32-S3-Touch-AMOLED-1.75-G, GPS SKU 31264.** Choose the GPS variant [direct from Waveshare](https://www.waveshare.com/esp32-s3-touch-amoled-1.75.htm), or the [matching RobotShop kit](https://www.robotshop.com/products/waveshare-esp32-s3-175-round-amoled-touch-display-development-board-466466-dual-microphones-gps-version). Don't order the 1.75C. Get a USB-C **data** cable; optional sound uses the kit's 8 Ω, 2 W speaker. No battery is required for USB power.
2. **Download or clone the repository.** Open the [buy, build and install PDF](docs/Desktop-Wizard-Buy-Build-Install.pdf). It covers Windows, macOS, and first boot. Install with [Install-Wizard.py](Install-Wizard.py) and the matching [prebuilt image set](Prebuilt/). No compiler is needed. Power up, flash, and test the display and touch before clipping the board into the case. If you need to restore the original demo, use [Waveshare’s factory image and recovery instructions](https://docs.waveshare.com/ESP32-S3-Touch-AMOLED-1.75/Firmware-Flashing).
3. **Print a fit test before the full case.** [Three-clip fit test STL](hardware/Elder-Stargazer-Rev-C-Three-Clip-Fit-Test.stl) · [Rev C two-color X2D project](hardware/Elder-Stargazer-Interior-Rev-C-Top-Clip-X2D.3mf) · [Hatch and USB fit checks](hardware/Elder-Stargazer-Hatch-USB-Fit-Checks.zip). Keep original scale. Try the actual board, cable, and back clips without force. The Rev B hatch and base fit checks still apply; use the Rev C STL for the board. Set your own printer before slicing.
4. **Power up with USB-C down.** Tap the physical top of the screen, fine-tune the angle, then Save. If alignment setup doesn't appear, swipe up and select Align screen.

The public build uses original electronic spell chimes instead of the private build’s stock macOS voice. It also uses Atkinson Hyperlegible under its [upstream SIL Open Font License](font/OFL.txt).

## Try it before buying the board

On macOS with Python 3 and Apple Command Line Tools installed, run `python3 Simulator/preview.py` from this repository and open the local address it prints. The Mac preview needs no board, cloud account, or API key.

## Firmware & testing

- ESP-IDF **5.5.1**, target **esp32s3**. From an activated ESP-IDF shell, run `idf.py build` inside [Firmware](Firmware/). The first build resolves versions in the project's lockfile.
- [Controls, known limitations, and troubleshooting](docs/CONTROLS.md)
- [Test commands](Tests/README.md) · [Third-party notices](Third-Party-Notices/)
- **Beta:** desktop behavior and image integrity checked; Rev C was sliced in Bambu Studio. The public firmware and revised case still need board-level and physical fit verification. The stock wizard contains no chatbot or cloud AI integration.
- [My AI Life on YouTube](https://www.youtube.com/@myailifewithmarc)

Project files are published for viewing and building. No blanket open-source license has been applied to project-owned material; dependencies retain their own licenses.
