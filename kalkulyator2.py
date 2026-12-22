a = int(input("Birinchi son: "))
b = int(input("Ikkinchi son: "))

print("Amalni tanlang: y (yig'indi), a (ayirma), k (ko'paytma), b (bo'linma), qol (qoldiq)")
c = input("Tanlang: ").strip().lower()

if c == "y":
    print("Yig'indi:", a + b)
elif c == "a":
    print("Ayirma:", a - b)
elif c == "k":
    print("Ko'paytma:", a * b)
elif c == "b":
    if b != 0:
        print("Bo'linma:", a / b)
    else:
        print("Xato: 0 ga bo'lish mumkin emas!")
elif c == "qol":
    if b != 0:
        print("Qoldiq:", a % b)
    else:
        print("Xato: 0 ga bo'lish mumkin emas!")
else:
    print("Noto'g'ri amal tanlandi!")