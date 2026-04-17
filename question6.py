def middle_char(s):
    length = len(s)

    if length % 2 == 0:
        mid1 = length // 2 - 1
        mid2 = length // 2
        return s[mid1] + s[mid2]
    else:
        mid = length // 2
        return s[mid]


text = input("Text: ")
print(middle_char(text))