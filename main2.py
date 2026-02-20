#65 62
cins = input("Gender(Male or Female):")
yas = int(input("Age:"))
if yas>=65 and cins == "Male":
    print("You can retire.")
elif yas>=62 and cins == "Female":
    print("You can retire.")
elif cins == "Male" or cins =="male" or cins =="MALE":
    qalanyas=65-yas
    print("You have",qalanyas,"years left to retire.")
elif cins == "Female" or cins =="female" or cins =="FEMALE":
    qalanyas=62-yas
    print("You have",qalanyas,"years left to retire.")
