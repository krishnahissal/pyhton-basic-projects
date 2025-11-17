x = input("Hello plz select\na.search student\nb.register\nc.delete\n")

if x == "a":
    print("no users till now")
elif x == "b":
    
    Name = input("Enter Your Name:")
    Age = input("Enter your Age:")
    bloodgrp = input("Enter Your BloodGrp:")
    contact = input("ENter Your CONTACT")
    location = input("enter your location")
    
    print(f"your name is {Name}\n you are {Age} yrs old \n your bloodgrp is {bloodgrp}\n contact num: {contact}\n location: {location}\n STORED SUCCESSFULLY!!")
elif x == "c":
    print("succesfully deleted!")
else:
    print("no such option!")