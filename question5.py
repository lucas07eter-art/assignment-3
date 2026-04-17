correct_user = "python"
correct_pass = "rules"

count = 0

while count < 5:
    user = input("Username: ")
    pw = input("Password: ")

    if user == correct_user and pw == correct_pass:
        print("Welcome")
        break
    else:
        print("Wrong")
        count = count + 1

if count == 5:
    print("Access denied")