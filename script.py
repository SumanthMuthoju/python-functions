def details():
    name=(input("Enter your name?"))
    age=(input("Enter your age?"))
    native=(input("Enter your native Place?"))
    course=(input("Enter your course?"))
    print(f"Hello",name,"your age is",age)
    print(f"your native place is",native,"to completet the course",course)
while True:
    op=int(input("Enter '1' to continue or '2' to exit"))
    if op==1:
        details()
    else:
        break




