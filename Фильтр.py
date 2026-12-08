N = int(input())

text = ""

for i in range(N):
    line = input()
    
    if line[:2] == r"%%":
        text += line[2:] + "\n"
    elif line[:4] != "####":
        text += line + "\n"

print(text)