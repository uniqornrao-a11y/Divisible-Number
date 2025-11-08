#Write to check a number is divisible by another number.
num1=int(input("Enter a number: "))
num2=int(input("Enter a number: "))
fldivision=num1//num2
quotient=num1/num2
if quotient-fldivision==0:
    print(f"{num1} is divisible by {num2}")
else:
    print(f"{num1} is not divisible by {num2}")