import hashlib

parol1 = "salom123"
parol2 = "salom123"
parol3 = "salom124"

print(hashlib.sha256(parol1.encode()).hexdigest())
print(hashlib.sha256(parol2.encode()).hexdigest())
print(hashlib.sha256(parol3.encode()).hexdigest())