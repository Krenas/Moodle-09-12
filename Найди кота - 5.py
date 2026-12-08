N = int(input())

text = ""

for i in range(N):
    line = input()
    
    if "кот" in line:
        for i1 in range(len(line)):
            if line[i1:i1+3] == "кот":
                text += f"{i+1} {i1+1}\n"

print(text)