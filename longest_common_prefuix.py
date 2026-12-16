strs = ["flower", "flow", "flight"]

prefix = ""

for i in range(len(strs[0])):
    char = strs[0][i]
    for word in strs:
        if i >= len(word) or word[i] != char:
            print(prefix)
            exit()
    prefix += char

print(prefix)
