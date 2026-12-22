with open("eslatma.txt", "r") as f:
    matn = f.read()

print(matn)    

with open("eslatma.txt", "r") as f:
    for qator in f:
        print("Qator:", qator.split())
    