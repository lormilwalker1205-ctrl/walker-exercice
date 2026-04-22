import psutil

limite = float(input("Digite o limite de espaço livre (%): "))

for p in psutil.disk_partitions():
    uso = psutil.disk_usage(p.mountpoint)

    livre = 100 - uso.percent

    print("\nPartição:", p.mountpoint)
    print("Uso:", uso.percent, "%")
    print("Livre:", livre, "%")

    if livre < limite:
        print(" ALERTA: Pouco espaço!")