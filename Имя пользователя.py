for i in input():
    o = ord(i)
    if not (97 <= o <= 122 or 48 <= o <= 57 or i == "_"):
        print("Неверный символ:", i)
        break
else:
    print("OK")
    