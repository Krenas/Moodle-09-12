line = input()

n = input()
b = input()

u = False
for i in n:
    if not (48 <= ord(n) <= 57):
        u = True
if (not u) and int(n) > len(line):
    u = True

if len(b) > 1 or u:
    print("ОШИБКА")
elif line[int(n)-1] == b:
    print("ДА")
else:
    print("НЕТ")