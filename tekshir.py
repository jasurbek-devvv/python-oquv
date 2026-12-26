import hashlib

togri_xesh = hashlib.sha256("salom123".encode()).hexdigest()

kiritilgan = input("Parolni kiriting: ")
kiritilgan_xesh = hashlib.sha256(kiritilgan.encode()).hexdigest()

if kiritilgan_xesh ==togri_xesh:
    print("Kirdingiz")
else:
    print("Parol noto'g'ri")    