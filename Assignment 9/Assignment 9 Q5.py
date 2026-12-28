def check():
    n = int(input("Enter a number: "))

    if n % 3 == 0 and n % 5 == 0:
        print("Divisible by 3 and 5")
    else:
        print("Not divisible by 3 and 5")

check()            
