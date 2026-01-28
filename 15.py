sequence = (10, 20, 56, 78, 89)
search_num = int(input("Enter a number to search in the sequence: "))
if search_num in sequence:
    print(f"{search_num} is present in the sequence.")
else:
    print(f"{search_num} is not in the sequence.")