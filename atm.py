
print("WELCOME TO ATM")

name = (input("enter your name!"))

    
print(f"hello {name}")

money = 0;
d = 0;
w = 0;
money = int(money)



 

while True:
    word = int(input("1.Check Balance\n2.Deposit\n3.Withdraw\n4.Exit")) 
   
    if word == 1:
      print(f"You have {money} Rs")
    elif word == 2:
      d = int(input("add amount:"))
      money = money + d 
      print(f"You have {money} Rs")
    elif word == 3:
      w = int(input("withdraw amount:"))
      money = money - w 
      print(f"You have {money} Rs")  
    elif word == 4:
     print(f"BYE {name}")  
     break
    else:
      print("invalid try again")