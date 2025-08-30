
"""
A menu-driven Data Analyzer & Transformer.
Covers: built-ins, UDFs, *args/**kwargs/__doc__, recursion, lambda, global, multiple return values,
1D & 2D lists, and sorting.
"""

DATA_STORE = {"mode": "1D", "data": []}  # global store

def input_data():
    """Ask user for 1D or 2D list input and save globally."""
    global DATA_STORE
    print("\nStep 1: Input Data")
    print("1 = 1D list, 2 = 2D list")
    pick = input("Please enter your choice: ").strip()
    if pick == "2":
        rows = int(input("How many rows for 2D list? "))
        grid = []
        for r in range(rows):
            row = [int(x) for x in input(f"Row {r+1} numbers (space separated): ").split()]
            grid.append(row)
        DATA_STORE = {"mode": "2D", "data": grid}
    else:
        arr = [int(x) for x in input("Enter data for a 1D array (separated by spaces): ").split()]
        DATA_STORE = {"mode": "1D", "data": arr}
    print("Data has been stored successfully!")

def builtin_summary():
    """Use len/sum/min/max to describe data."""
    if DATA_STORE["mode"] == "1D":
        arr = DATA_STORE["data"]
        if not arr:
            print("No data yet.")
            return
        print("\nData Summary:")
        print("- Total elements:", len(arr))
        print("- Minimum value:", min(arr))
        print("- Maximum value:", max(arr))
        print("- Sum of all values:", sum(arr))
        print("- Average value:", round(sum(arr)/len(arr), 2))
    else:
        grid = DATA_STORE["data"]
        if not grid:
            print("No data yet.")
            return
        flat = [n for row in grid for n in row]
        print("\nData Summary (2D treated as flat):")
        print("Rows:", len(grid), "| Cols (varies)")
        print("- Total elements:", len(flat))
        print("- Minimum value:", min(flat))
        print("- Maximum value:", max(flat))
        print("- Sum of all values:", sum(flat))
        print("- Average value:", round(sum(flat)/len(flat), 2))
        print("\nGrid:")
        for row in grid:
            print(" ".join(str(v) for v in row))

def fact(n):
    """Recursive factorial calculation."""
    return 1 if n<=1 else n*fact(n-1)

def do_factorial():
    """Prompt number and show factorial using recursion."""
    x = int(input("Enter a number to calculate its factorial: "))
    print(f"Factorial of {x} is: {fact(x)}")

def filter_lambda():
    """Filter values using lambda + filter/map based on a threshold."""
    if DATA_STORE["mode"] != "1D":
        print("Filtering demo uses 1D list. Switch to 1D input.")
        return
    arr = DATA_STORE["data"]
    if not arr:
        print("No data yet.")
        return
    thr = int(input("Enter a threshold value to keep values >= threshold: "))
    kept = list(filter(lambda z: z >= thr, arr))
    doubled = list(map(lambda k: k*2, kept))
    print("Filtered Data (values >= threshold):", kept)
    print("After map (double):", doubled)

def stats_multi():
    """Return min, max, sum, average as multiple values."""
    data = DATA_STORE["data"]
    seq = data if DATA_STORE["mode"] == "1D" else [n for r in data for n in r]
    if not seq:
        print("No data yet.")
        return
    mn, mx, sm = min(seq), max(seq), sum(seq)
    avg = sm/len(seq)
    return mn, mx, sm, avg

def sort_data():
    """Sort 1D list in-place with .sort() or sort each row of 2D using sorted()."""
    if DATA_STORE["mode"] == "1D":
        arr = DATA_STORE["data"]
        if not arr:
            print("No data yet.")
            return
        print("Choose sorting option: 1) Asc  2) Desc")
        ch = input("Enter: ").strip()
        arr.sort(reverse=(ch=="2"))
        print("Sorted 1D data:", arr)
    else:
        grid = DATA_STORE["data"]
        if not grid:
            print("No data yet.")
            return
        print("Sorting each row with sorted() (new list):")
        new_grid = [sorted(row) for row in grid]
        print("Old grid:")
        for r in grid: print(r)
        print("New grid:")
        for r in new_grid: print(r)

def show_kwargs(**info):
    """Print key-value pairs provided as summary using **kwargs."""
    for k,v in info.items():
        print(f"- {k}: {v}")

def show_args(*vals):
    """Show any number of positional values using *args."""
    print("Values:", " | ".join(str(v) for v in vals))


def show_menu():
    print("\nMain Menu:")
    print("1. Input Data")
    print("2. Display Data Summary (Built-in Functions)")
    print("3. Calculate Factorial (Recursion)")
    print("4. Filter Data by Threshold (Lambda Function)")
    print("5. Sort Data")
    print("6. Display Dataset Statistics (Return Multiple Values)")
    print("7. Help: Function Docs")
    print("8. Exit Program")

def help_docs():
    """List docstrings from main functions."""
    funcs = [input_data, builtin_summary, do_factorial, filter_lambda, sort_data, stats_multi, show_kwargs, show_args]
    print("\nFunction docs:")
    for f in funcs:
        print(f"- {f.__name__}: {(f.__doc__ or '').strip()}")

# main loop
while True:
    show_menu()
    choice = input("Please enter your choice: ").strip()
    if choice == "1":
        input_data()
    elif choice == "2":
        builtin_summary()
    elif choice == "3":
        do_factorial()
    elif choice == "4":
        filter_lambda()
    elif choice == "5":
        sort_data()
    elif choice == "6":
        result = stats_multi()
        if result:
            mn, mx, sm, avg = result
            show_args(mn, mx, sm, round(avg,2))
            show_kwargs(minimum=mn, maximum=mx, total_sum=sm, average=round(avg,2))
    elif choice == "7":
        help_docs()
    elif choice == "8":
        print("Thank you for using the Data Analyzer and Transformer Program. Goodbye!")
        break
    else:
        print("Invalid option. Try again.")
