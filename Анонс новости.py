max = int(input())
N = int(input())

text = ""

for i in range(N):
    line = input()
    
    if len(line) <= max-3:
        text += line
    else:
        text += line[:(max-3)] + "..."
        
    text += "\n"
    
print(text)