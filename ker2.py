import psutil
import time

limite = float(input("Limite de alerta (%): "))

while True:
    mem = psutil.virtual_memory()
    print(f"\nRAM usada: {mem.percent}%")
    
    if mem.percent > limite:
        print(f"*** ALERTA: limite excedido ({limite}%) ***")
    
    time.sleep(2)