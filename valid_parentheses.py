s = input("Enter brackets: ")

g = []
dic = {
    ")": "(",
    "]": "[",
    "}": "{",
}

is_valid = True

for i in s:
    if i in dic:
        if not g or g[-1] != dic[i]:
            is_valid = False
            break
        g.pop()
    else:
        g.append(i)

if is_valid and len(g) == 0:
    print(True)
else:
    print(False)
