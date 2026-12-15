
import os
import time
import platform
import psutil
from datetime import datetime


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def get_status(value):
    if value < 50:
        return "NORMAL"
    elif value < 80:
        return "MODERATE"
    return "HIGH"


def system_dashboard():
    clear_screen()

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")
    battery = psutil.sensors_battery()

    print("=" * 50)
    print("              P Y P U L S E")
    print("           SYSTEM MONITOR v1.0")
    print("=" * 50)

    print(f"\n  OS          : {platform.system()}")
    print(f"  Machine     : {platform.machine()}")
    print(f"  Processor   : {platform.processor()}")
    print(f"  Time        : {datetime.now().strftime('%H:%M:%S')}")

    print("\n" + "-" * 50)
    print("              SYSTEM RESOURCES")
    print("-" * 50)

    print(f"\n  CPU Usage   : {cpu}%")
    print(f"  CPU Status  : {get_status(cpu)}")

    print(f"\n  RAM Usage   : {memory.percent}%")
    print(f"  RAM Used    : {memory.used / (1024**3):.2f} GB")
    print(f"  RAM Total   : {memory.total / (1024**3):.2f} GB")

    print(f"\n  Disk Usage  : {disk.percent}%")
    print(f"  Disk Used   : {disk.used / (1024**3):.2f} GB")

    if battery:
        print(f"\n  Battery     : {battery.percent}%")
        print(f"  Charging    : {'Yes' if battery.power_plugged else 'No'}")
    else:
        print("\n  Battery     : Not available")

    print("\n" + "=" * 50)
    print("       Monitoring your system in real time")
    print("       Press CTRL + C to exit")
    print("=" * 50)


try:
    while True:
        system_dashboard()
        time.sleep(2)

except KeyboardInterrupt:
    print("\n\nPyPulse stopped. Goodbye!")
