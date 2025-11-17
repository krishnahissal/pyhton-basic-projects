
marks = int(input("Enter Your Marks ?/100 "))

marks = int(marks)


if marks <= 34:
    print("E FAILED!")
elif marks <= 55:
    print("D+ PASS!")
elif marks <= 75:
    print("C+ you are passed!")
elif marks <= 85:
    print("B+ Awesome you got good marks!")
elif marks <= 100:
    print("A+ WOW great marks!")
elif marks == 35:
    print("BOUNDARY PASS!")