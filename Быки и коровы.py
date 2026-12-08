line_1 = input()
line_2 = input()

b, k = 0, 0

for i in range(len(line_1)):
    k_u = False
    for i1 in range(len(line_2)):
        if line_1[i] == line_2[i1] and i == i1:
            b += 1
            break
        elif line_1[i] == line_2[i1]:
            k_u = True
    else:
        if k_u:
            k += 1
            
print(b, k)