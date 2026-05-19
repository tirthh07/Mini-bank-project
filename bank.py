balance = 10000

print("Welcome the Bank")
print("Available services 👇")

print("1.Check Balance :✅")
print("2.Withdraw :🛫")
print("3.Deposit :➕")
print("4.Exit:👋")

ch=int(input("Enter Your Choice ->"))
if ch==1:
    print("*** Availabe Balance ***",balance)
elif ch==2:
    amt = int(input("Enter Withdraw Amount ="))
    if amt > balance :
        print("🫵🤏")
    else:
        balance -= amt
        print("Withdraw successful")
        print("Available balance 💰=>",balance)
elif ch==3:
    amt = int(input("Enter deposit Amount ="))
    balance += amt
    print("Total Balance 💸=>",balance)
else :
    print("Invalid Choice")


