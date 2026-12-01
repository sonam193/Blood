name = input("Enter donor name: ")
age = float(input("Enter donor age: "))
weight = float(input("Enter donor weight: "))
blood = input("Enter blood group: ")
if age >= 18 and age <= 65 and weight >= 50:
    print("Eligible")
else:
    print("Not Eligible")
if blood == "B-" or blood == "AB+" or blood == "AB-" or blood == "O+":
    print("Cannot donate")
else:
    print("Can donate")