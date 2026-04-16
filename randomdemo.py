import random
def random_number():
    return random.randint(1, 100)   
print("Random number between 1 and 100:", random_number())

empty_list = []
for i in range(5):
    empty_list.append(random_number())
print("List of 5 random numbers between 1 and 100:", empty_list)

expenses=[10.3,15,12,231.5,100]
sum=0
for expense in expenses:
    sum += expense
print("Total expenses:", sum)

#range 

#for i in range(1,11): 
 #   float(input("Enter a number: "))
    #print(i)    
    
#=====================mortgage calculator===========================

money_owed =float(input('Enter the amount of money: \n'))
apr = float(input('Enter the annual percentage rate (APR) as a decimal: \n'))
months = int(input('Enter the number of months: \n'))   
monthly_payment = money_owed * (apr / 12) / (1 - (1 + apr / 12) ** (-months))
print("Monthly payment:", monthly_payment)
interest_paid = monthly_payment * months - money_owed
print("Total interest paid:", interest_paid)    
    
    