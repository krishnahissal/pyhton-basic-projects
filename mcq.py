
print("HELLO!!!")

name = input("Plz enter your name!")

print(f"{name} ready to play ?")

decision = input("?")

ascore = 0

if decision =="yes":
    x = input("how many wheels car have?\na.4\nb.2\nc.3\nd.1\n")
    if x == "4" or x == "a":
     print("correct!") 
     ascore += 2
    else:
     print("incorrect") 
     ascore -= 1;
    print(ascore)
    x = input("which phone has apple os?\na.nothing\nb.samsung\nc.oppo\nd.iphone\n")
    if x == "iphone" or x == "d":
      print("correct!")   
      ascore = ascore + 1; 
    else:
      print("incorrect")  
      ascore = ascore - 1;
    print(ascore)
    x = input("sin0 ? \na.0\nb.1\nc.2\nd.3\n")
    if x == 0 or x == "a":
      print("correct!")  
      ascore = ascore + 1;
      print(f"{name} your total score is {ascore}")
    else:
      print("incorrect")  
      aascore = ascore - 1; 
    print(ascore)
    print(f"{name} your total score is {ascore}")