dictbek = {}

with open("input.txt", "r", encoding="utf-8") as file:
    for line in file:
        if line.strip() in dictbek:
            dictbek[line.strip()] += 1
        else:
            dictbek[line.strip()] = 1

listbek = sorted(dictbek.items(), key=lambda item: item[1], reverse=True)
ans = 1

for i in range(1, 4):
    key, val = listbek[-i]
    ans *= int(key)

print(ans)



