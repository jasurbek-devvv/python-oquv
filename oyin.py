sir = 3
taxmin = 0

while taxmin != sir:
    taxmin = int(input("Sonni toping (1-10): "))
    if taxmin < sir:
        print("Kattaroq")
    elif taxmin > sir:
        print("Kichikroq")

print("Topdingiz!")            