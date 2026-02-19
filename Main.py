print("---- DIGITAL SHAPE GENERATOR ----")
print("1. Square")
print("2. Right Angle Triangle")
print("3. Pyramid")	
print("4. X Shape")
print("5. Circle")

choice = int(input("Enter your choice: "))

if choice == 1:
    n = int(input("Enter size: "))
    for i in range(n):
        for j in range(n):
            print("*", end=" ")
        print()

elif choice == 2:
    n = int(input("Enter height: "))
    for i in range(1, n+1):
        for j in range(i):
            print("*", end=" ")
        print()

elif choice == 3:
    n = int(input("Enter height: "))
    for i in range(1, n+1):
        print(" "*(n-i) + "* "*i)

elif choice == 4:
    n = int(input("Enter size: "))
    for i in range(n):
        for j in range(n):
            if i == j or i + j == n - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()

elif choice == 5:
    r = int(input("Enter radius: "))
    for y in range(-r, r+1):
        for x in range(-r, r+1):
            if x*x + y*y <= r*r:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()

else:
    print("Invalid choice")






