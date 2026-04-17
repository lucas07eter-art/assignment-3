small = None
big = None

while True:
    s = input("Number: ")

    if s == "":
        break

    num = float(s)

    if small is None or num < small:
        small = num

    if big is None or num > big:
        big = num

print("Smallest:", small)
print("Largest:", big)