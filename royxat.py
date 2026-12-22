mevalar = ["olma", "anor", "uzum"]

print(mevalar)
print(mevalar[0])
print(mevalar[2])
print(len(mevalar))

mevalar.append("banan")
print(mevalar)

mevalar.remove("anor")
print(mevalar)

for meva in mevalar:
    print("Men", meva, "yaxshi ko'raman")