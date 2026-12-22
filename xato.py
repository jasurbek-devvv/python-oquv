try:
    son = int(input("Son kiriting: "))
    print("Siz kiritgan son:", son)
except:
    print("Bu son emas!")

print("Dastur davom etyapti")

try:
    son = int(input("Son kiriting: "))
    print("100 ni", son, "ga bo'lsak:", 100 / son)
except ValueError:
    print("Bu son emas!")
except ZeroDivisionError:
    print("Nolga bo'lib bo'lmaydi!")    