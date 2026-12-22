talaba = {
    "ism": "Jasurbek",
    "yosh": 20,
    "kurs": 2
}

print(talaba)
print(talaba["ism"])
print(talaba["kurs"])

talaba["yosh"] = 21
talaba["fakultet"] = "Telekomunikatsiya"
print(talaba)

for kalit in talaba:
    print(kalit, ":", talaba[kalit])