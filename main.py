#project
import time
def email(name,emails):
    if '@' in emails and '.' in emails:
        return True
    else:
        return False
def add_email():
    name = input('Enter your name')
    emails = input('Enter your email')

    print('Checking user name....')
    time.sleep(2)
    print('Validating your email address....')
    time.sleep(2)
    if email(name,emails):
        print(f'User {name} with {emails} successfully added')
    else:
        print('Invalid email format.Registration failed')

add_email()




#project
def salary(salary_user,bonus,total):
    return f'Final salary after tax:{(salary_user+bonus)-total} $'

def total_salary():
    while True:
        salary_user = input('Enter your base salary')
        if salary_user.isdigit():
            salary_user = float(salary_user)
            break
        else:
            print('Enter the right salary')
    while True:
        bonus = input('How much bonus did you get?')
        if bonus.isdigit():
            bonus = float(bonus)
            break
        else:
            print('Enter the right bonus')

    total=(salary_user+bonus)*0.15
    print(salary(salary_user, bonus, total))

total_salary()










def take_order(names):
    print(f'Welcome to our restaurant {names}')
    print('order taken successfully.')
    print(thank_customer(names))
def thank_customer(names):
    return f'thank you {names} for choosing our restaurant'

take_order(input('What is your name'))





#project:
def greet_person(name):
    greeting_message=f'hello {name}, How are you?'
    return greeting_message
user_name=input('Enter your name')
result=greet_person(user_name)
print(result)
#reducing lines:
def greet_person(name):
     return f'hello {name}, How are you?'
print(greet_person(input('Enter your name')))


#Projct:

def calculate(price,quantity):
    return price*quantity
while True:
    while True:

        budget=input('Enter your spending budget:')
        if budget.isdigit():
            budget=int(budget)
            break
        else:
            print('Please enter a budget')
    item=input('Enter the item you want to buy')
    while True:
        number_of_items=input(f'How many {item}s do you want to buy?')
        if number_of_items.isdigit():
            number_of_items=int(number_of_items)
            break
        else:
            print('Enter the right number')
    while True:
       prices=input(f'Enter the price per {item}')
       if prices.isdigit():
           prices=int(prices)
           break
       else:
           print('Please enter the right price')
    number=calculate(price=prices,quantity=number_of_items)
    if number>budget:
        print('Warning:your purchase exceeds your daily budget')
    else:
        print('Purchase successful! Enjoy your new item.')
    continue_calculating=input('Do you want to continue? y/n').lower()
    if continue_calculating!='y':
        break

#Project
def my_function():
    print('Welcome to the program')
def my_function2():
    print('Thanks for using the program.See you soon')
my_function()
press=input('Press enter to exit')
my_function2()
def my_function3():
    print('that is  good from you you are generous and friendly')
def my_function4():
    print('that is bad from you are main and ordinary you should help other ')
def my_function5():
    print('invalid input please type yes or no')
helping=input('do you help other people yes or no ?').lower()
if helping=='yes':
    my_function3()
elif helping=='no':
    my_function4()
else:
    my_function5()