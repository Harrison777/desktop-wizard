"""Cross-platform installer for the matching Wizard 4.2 images."""
import argparse, hashlib, subprocess, sys
from pathlib import Path

kit = Path(__file__).resolve().parent / "Prebuilt"
parser = argparse.ArgumentParser(description=__doc__)
mode = parser.add_mutually_exclusive_group(required=True)
mode.add_argument("--list", action="store_true", help="list serial ports; write nothing")
mode.add_argument("--check", action="store_true", help="verify kit files; write nothing")
mode.add_argument("--port", help="program the exact serial port after a confirmation")
parser.add_argument("--baud", default="460800", choices=["460800", "115200"])
args = parser.parse_args()
if args.list:
    raise SystemExit(subprocess.call([sys.executable, "-m", "serial.tools.list_ports", "-v"]))
images = ("bootloader.bin", "partition-table.bin", "elder_stargazer.bin")
expected = dict(line.split()[::-1] for line in (kit / "SHA256SUMS.txt").read_text().splitlines() if line.strip())
for name in images:
    if hashlib.sha256((kit / name).read_bytes()).hexdigest() != expected.get(name):
        parser.exit(2, "Image checksum did not match: " + name + "\n")
if args.check:
    print("All three Wizard 4.2 files match the kit checksums.")
    raise SystemExit(0)
print("Selected port:", args.port)
print("Only proceed for Waveshare GPS SKU 31264 (not the 1.75C). This replaces the software currently on the board.")
if input("Type FLASH to install: ").strip() != "FLASH":
    parser.exit(1, "Canceled without writing.\n")
command = [sys.executable, "-m", "esptool", "--chip", "esp32s3", "--port", args.port, "--baud", args.baud,
    "--before", "default_reset", "--after", "hard_reset", "write_flash", "--flash_mode", "dio",
    "--flash_freq", "80m", "--flash_size", "16MB", "0x0", images[0],
    "0x8000", images[1], "0x10000", images[2]]
raise SystemExit(subprocess.call(command, cwd=kit))
