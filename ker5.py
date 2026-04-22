import psutil
import time

print("Medindo tráfego de rede...")
time.sleep(1)

antigo = psutil.net_io_counters()
time.sleep(1)
novo = psutil.net_io_counters()

down = (novo.bytes_recv - antigo.bytes_recv) / 1024
up = (novo.bytes_sent - antigo.bytes_sent) / 1024

print(f"  Download: {down:.2f} KB/s")
print(f"  Upload: {up:.2f} KB/s")