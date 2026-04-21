#1. Membership operators (in, not in)
Python
lst = [10, 20, 30, 40, 50]

num = int(input("Enter a number: "))

if num in lst:
    print("Number is present in the list")
else:
    print("Number is not present in the list")

if num not in lst:
    print("Number is NOT present (using not in)")
#2. Indexing, negative indexing, slicing
Python
lst = [10, 20, 30, 40, 50]

print("List:", lst)

# Indexing
print("First element:", lst[0])
print("Third element:", lst[2])

# Negative Indexing
print("Last element:", lst[-1])
print("Second last element:", lst[-2])

# Slicing
print("Elements from index 1 to 3:", lst[1:4])
print("First three elements:", lst[:3])
print("Last three elements:", lst[-3:])
#3. Update, append, insert, delete
Python
lst = ["apple", "banana", "cherry"]

print("Original list:", lst)

# Update
lst[1] = "mango"
print("After update:", lst)

# Append
lst.append("orange")
print("After append:", lst)

# Insert
lst.insert(1, "grapes")
print("After insert:", lst)

# Delete
lst.remove("apple")
print("After remove:", lst)

del lst[1]
print("After delete using del:", lst)
# 4. Basic operations (concatenation, repetition, length, max, min)
Python
lst1 = [1, 2, 3]
lst2 = [4, 5, 6]

# Concatenation
print("Concatenation:", lst1 + lst2)

# Repetition
print("Repetition:", lst1 * 2)

# Length
print("Length of list1:", len(lst1))

# Maximum
print("Maximum:", max(lst2))

# Minimum
print("Minimum:", min(lst2))
