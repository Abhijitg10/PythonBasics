amount=110
tax=0.06
total=amount+amount*tax
print("The total amount is", total)
#==============================================

name='John Doe'
print("Hello, ", name)  
#==============================================

namestring="John  Doe"
print("Hello, ", namestring)  
#=================input =============================

myname = input("What is your name? ")
print("Hello, ", myname)

#=================input float =============================

amount = float(input("Enter the amount: "))
tax = float(input("Enter the tax rate (as a decimal): "))
total = amount + amount * tax
print("The total amount is", total) 

#=================input int=============================
age = int(input("Enter your age: "))
print("You are", age, "years old.") 

#=================string  =============================
str='test sring with spaces'
strng="next string"

print(str+" "+strng )
#=================input =============================
x=10
y=20    
if x > y:
    print("x is greater than y")
else:
    print("x is not greater than y")    
    
if x == y:
    print("x is equal to y")
else:
    print("x is not equal to y")    
    #=================input conditional-Decision  =============================

temp=75
if temp > 90:
    print("It's hot outside.")
elif temp > 70:
    print("It's warm outside.") 
elif temp > 50:
    print("It's cool outside.") 
else:
    print("It's cold outside.") 
    #=================logical operators and or not=============================
  
    temperature = 85
    if temperature > 80 and temperature < 100:
        print("It's a nice day.")
    elif temperature <= 80 or temperature >= 100:
        print("It's not a nice day.")
    elif not (temperature > 80 and temperature < 100):
        print("It's not a nice day.")
        
#=================for loop=============================
for i in range(5):  
    print("Iteration", i)
#=================while loop=============================
count = 0
while count < 5:
    print("Count is", count)
    count += 1  