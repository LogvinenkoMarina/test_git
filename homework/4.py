str1 = input("Введите первую строку: ")
str2 = input("Введите вторую строку: ")
if len(str1) != len(str2) + 1:
    print(False)
else:
    found = False
    for i in range(len(str1)):
        new_str = str1[:i] + str1[i + 1:]
        if new_str == str2:
            found = True
            break
    print(found)