name = input("Enter donar name:")
age = float(input("Enter donar age:"))
weight = float(input("Enter donar weight:"))
if(age>=18 and age<=65 and weight<=50):
    print("Eligible")
else:
    print("Not Eligible")