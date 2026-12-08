min_line = None
max_line = ""

while True:
    line = input()
    
    if line == 'стоп':
        break
    
    if min_line == None or len(line) < len(min_line):
        min_line = line
    if len(line) > len(max_line):
        max_line = line
        
for i in min_line:
    if not i in max_line:
        print("НЕТ")
        break
else:
    print("ДА")