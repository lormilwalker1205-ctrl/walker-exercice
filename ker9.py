import psutil

for part in psutil.disk_partitions():
    try:
        uso = psutil.disk_usage(part.mountpoint)
        print(f"{part.device} - {uso.free / (1024**3):.1f} GB livres de {uso.total / (1024**3):.1f} GB")
    except:
        print(f"{part.device} - Acesso negado")