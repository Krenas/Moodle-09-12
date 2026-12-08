N = int(input())

text = ""

for i in range(N):
    line = input()
    
    n = line[:3]
    if n == "Не " or n == "не ":
        line = line[3:]
    
    text += line + "\n"
    
print(text)