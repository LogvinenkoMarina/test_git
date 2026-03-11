str1 = input("Введите первую строку: ")
str2 = input("Введите вторую строку: ")
longsub = ""
maxlen = 0
for i in range(len(str1)):
    for j in range(i + 1, len(str1) + 1):
        sub = str1[i:j]
        if sub in str2:
            if len(sub) > maxlen:
                maxlen = len(sub)
                longsub = sub

print(longsub)