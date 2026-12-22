Ismlar = ["Akmal", "Ilyos", "Bunyod"]

print(Ismlar)
print(Ismlar[0])
print(Ismlar[2])
print(len(Ismlar))

Ismlar.append("Ulug'bek")
print(Ismlar)

Ismlar.remove("Bunyod")
print(Ismlar)

for Ism in Ismlar:
    print("Mening", Ism, "do'stim")

yangi = input("Yana bitta ism kiriting: ")
Ismlar.append(yangi)