age = int(input("Entered number is :"))

if age < 0:
    print("This is not correct age")
elif age < 18:
    print("The person is minor")
elif age < 60:
    print("The person is adult")