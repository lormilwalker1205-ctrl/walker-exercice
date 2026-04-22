import psutil
import time
import os

while True:
    os.system("cls" if os.name == "nt" else "clear")
    
    ram = psutil.virtual_memory()
    cpu = psutil.cpu_percent(interval=1)
    disco = psutil.disk_usage("C:" if os.name == "nt" else "/")
    rede = psutil.net_io_counters()
    
    print("=== PAINEL DE MONITORAMENTO ===\n")
    print(f"RAM: {ram.percent}% usado ({ram.used / (1024**2):.0f} MB / {ram.total / (1024**2):.0f} MB)")
    print(f"CPU: {cpu}%")
    print(f"Disco: {disco.percent}% usado ({disco.free / (1024**3):.1f} GB livres)")
    print(f"Rede (desde início): down {rede.bytes_recv / (1024**2):.1f} MB  up {rede.bytes_sent / (1024**2):.1f} MB")
    
    time.sleep(2)