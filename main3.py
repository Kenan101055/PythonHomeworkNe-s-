il= int(input("Enter year:"))
if (il % 4 == 0 and il % 100 != 0) or (il % 400 == 0):
    print("Long year")
else:    print("Short year")