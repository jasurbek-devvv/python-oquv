loginlar = {
    "github": "jasur123",
    "telegram": "jasur_uz",
    "gmail": "jasur2007"  
}

sayt = input("Qaysi sayt ? ")

try:
    print(loginlar[sayt])

except KeyError:
    print("Bunday sayt yo'q")    

if sayt in loginlar:
    print(loginlar[sayt])
else:
    print("Bunday sayt yo'q")        