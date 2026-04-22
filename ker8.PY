import psutil
import platform

print(f"Modelo: {platform.processor()}")
print(f"NUcleos físicos: {psutil.cpu_count(logical=False)}")
print(f"NUcleos lógicos: {psutil.cpu_count(logical=True)}")
freq = psutil.cpu_freq()
print(f"Frequência: {freq.current:.0f} MHz" if freq else "Frequência: N/A")
print("N° de série: Não disponível em Python")