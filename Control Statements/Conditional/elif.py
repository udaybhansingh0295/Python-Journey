age = int(input("Enter you age: "))
if (age >= 18 and age < 101):
    print("You can vote!")

elif age >= 101:
    print("Greater than!")

elif age <= 0:
    print('Invalid age!')

else:
    print("Erro occurred")