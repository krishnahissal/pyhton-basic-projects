print("WELCOME TO ATM")

name = input("Enter your name: ")
print(f"Hello {name}")

money = 0  # starting balance

while True:
    word = int(input("\n1.Check Balance\n2.Deposit\n3.Withdraw\n4.Exit\nChoose: "))

    if word == 1:
        print(f"You have {money} Rs")

    elif word == 2:
        d = int(input("Add amount: "))
        money += d
        print(f"You deposited {d} Rs. Now you have {money} Rs")

    elif word == 3:
        w = int(input("Withdraw amount: "))
        if w <= money:
            money -= w
            print(f"You withdrew {w} Rs. Now you have {money} Rs")
        else:
            print("Insufficient balance!")

    elif word == 4:
        print(f"BYE {name}")
        break  # exits the loop

    else:
        print("Invalid option, try again!")
