
balance = 9000
min_balance = 2000 

ask = input('Press W to Withdraw :')

if (ask == 'w'):
    withdraw = int(input("Enter the amount you want to withdraw: "))

    if (withdraw <= 0):
        print("You have entered an invalid input.")

    else :    

        if (balance - withdraw <= min_balance):
            print("Card Declined ! you may use up your minimum balance")
        else:
            balance = balance - withdraw
            print(f'Your remaining balance is {balance}')    
else:
    print("you have entered an invalid input.")        