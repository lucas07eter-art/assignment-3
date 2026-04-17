while True:
    inch = float(input("Inches: "))

    if inch < 0:
        break

    cm = inch * 2.54
    print("cm:", cm)