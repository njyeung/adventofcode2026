import re

content = ""

with open("input.txt", "r") as f:
    content = f.read()

buttons = content.split(" ")

def process_token(current: int, tok: str) -> int:
    if re.findall(r"\[\d\]", tok): # [1]
        match = re.search(r"\[(\d)\]", tok)
        num1 = int(match.groups()[0])
        if current == 0:
            return num1
        return int(str(current) + str(num1))
    elif re.findall(r"\[\*\d\]", tok): # [*1]
        match = re.search(r"\[\*(\d)\]", tok)
        num1 = int(match.groups()[0])
        return current * num1
    elif re.findall(r"\[/\d\]", tok): # [/1]
        match = re.search(r"\[/(\d)\]", tok)
        num1 = int(match.groups()[0])
        return current // num1
    elif re.findall(r"\[\d->\d\]", tok): # [1->2]
        match = re.search(r"\[(\d)->(\d)]", tok)
        str1 = match.groups()[0]
        str2 = match.groups()[1]
        ret = ""
        for c in str(current):
            if c == str1:
                ret = ret + str2
            else:
                ret = ret + c
        return int(ret)
    elif re.findall(r"\[oct\]", tok): # [oct]
        return int(oct(current)[2:])
    elif re.findall(r"\[bksp\]", tok): #[bksp]
        if len(str(current)) == 1:
            return 0
        return int(str(current)[:len(str(current))-1])

res = set()
def recursive(current, depth):
    res.add(current)
    if depth < 4:
        for action in buttons:
            nextNum = process_token(current, action)
            recursive(nextNum, depth + 1)

recursive(0, 1)

result = 0
for i in res:
    result += i
print(result)
