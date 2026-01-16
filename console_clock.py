# console_clock.py
import time
import datetime
import os
import platform

def clear_console():
    # Cross-platform console clear
    if platform.system() == "Windows":
        os.system("cls")
    else:
        os.system("clear")

def run_clock(fmt_24=True):
    """
    fmt_24: True for 24-hour format, False for 12-hour with AM/PM
    """
    try:
        while True:
            now = datetime.datetime.now()
            if fmt_24:
                current = now.strftime("%H:%M:%S")
            else:
                current = now.strftime("%I:%M:%S %p")  # 12-hour with AM/PM

            clear_console()
            print("=== Digital Clock ===")
            print(current)
            print("(press Ctrl+C to quit)")
            # Sleep until next second boundary to keep the seconds in sync
            time.sleep(1 - (time.time() % 1))
    except KeyboardInterrupt:
        print("\nClock stopped.")

if __name__ == "__main__":
    # Change to False to see 12-hour format
    run_clock(fmt_24=True)
