def juftmi(son):
    return son % 2 == 0

def kvadrat(son):
    return son * son

x = int(input("Son kiriting: "))

print("Juftmi:", juftmi(x))
print("Kvadrati:", kvadrat(x))

if  juftmi(x):
    print(x, "juft son")
else:
    print(x, "toq son")    