sequence = (10, 20, 56, 78, 89)
search_num = int(input("Enter number to search:"))
if search_num in sequence:
    print(search_num, " is present in the sequence.")
else:
    print(search_num, " is not in the sequence.")
    