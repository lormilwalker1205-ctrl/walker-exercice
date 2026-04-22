import psutil
import time
from datetime import datetime

while True:
    cpu = psutil.cpu_percent(interval=1)
    agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("cpu_log.txt", "a") as f:
        f.write(f"{agora} - CPU: {cpu}%\n")
    print(f"{agora} - CPU: {cpu}%")
    time.sleep(5)