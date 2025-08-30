print("Welcome to Leo's Pattern & Analyzer")

while True:
    print("\nMenu:")
    print("1.Pattern")
    print("2.Number Analysis")
    print("3.Exit")

    ch = input("Enter: ")
    if ch == "1":
        rws = int(input("Row count: "))
        if rws <= 0:
            print("Invalid. break.")
            break
        for i in range(rws):
            for j in range(i+1):
                print("*", end="")
            print()
    elif ch == "2":
        a = int(input("Start num: "))
        b = int(input("End num: "))
        if a > b:
            print("Invalid range.")
            continue
        sm = 0
        for k in range(a, b+1):
            if k % 2 == 0:
                print(k, "even")
            else:
                print(k, "odd")
            sm += k
        print("Sum:", sm)
    elif ch == "3":
        print("Exit program.")
        break
    else:
        print("Not valid")
