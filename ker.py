import psutil

mem = psutil.virtual_memory()

print(f"Total : {mem.total / (1024**2):.2f} Mo")
print(f"Utilisée : {mem.used / (1024**2):.2f} Mo")
print(f"Libre : {mem.available / (1024**2):.2f} Mo")
print(f"Usage : {mem.percent}%")
print("--" * 30)