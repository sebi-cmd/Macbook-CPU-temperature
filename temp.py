import subprocess
import time
from datetime import datetime

def get_cpu_temp():
    try:
        output = subprocess.check_output(["osx-cpu-temp"]).decode("utf-8")
        return output.strip()
    except Exception as e:
            return f"Fehler: {e}"

if __name__ == "__main__":
    try:
        while True:
            now = datetime.now().strftime("%H:%M:%S")
            temp = get_cpu_temp()
            print(f"[{now}] CPU Temperatur: {temp}")
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nProgramm beendet.")
