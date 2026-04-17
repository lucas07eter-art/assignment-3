def make_acronym(text):
    words = text.split()
    result = ""

    for w in words:
        result = result + w[0].upper()

    return result


phrase = input("Phrase: ")
print(make_acronym(phrase))
