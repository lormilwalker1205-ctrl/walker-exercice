import psutil

print(f"{'Disco':<20} {'Total (GB)':<12} {'Usado (GB)':<12} {'Livre (GB)':<12} {'Uso %':<8}")
print("-" * 70)

for part in psutil.disk_partitions():
    try:
        uso = psutil.disk_usage(part.mountpoint)
        print(f"{part.device:<20} {uso.total / (1024**3):<12.2f} "
              f"{uso.used / (1024**3):<12.2f} {uso.free / (1024**3):<12.2f} "
              f"{uso.percent:<8.1f}")
    except PermissionError:
        print(f"{part.device:<20} [Acesso negado]")
    