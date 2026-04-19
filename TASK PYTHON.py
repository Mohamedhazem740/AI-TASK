# 1\ Swap two numbers
a, b = 10, 20
a, b = b, a
print(f"1. Swapped: a={a}, b={b}")
#-------------------------------------------------------------------------------------
# 2\ How To Find Factorial of A Number
import math
n = 5
print(f"Factorial of {n}: {math.factorial(n)}")
#-------------------------------------------------------------------------------------
# 3\ Print Fibonacci Series
print("Fibonacci Series:", end=" ")
f1, f2 = 0, 1
for _ in range(10):
    print(f1, end=" ")
    f1, f2 = f2, f1 + f2
print()
#-------------------------------------------------------------------------------------
# 4\ How To Find Length of a List
L = [1, 2, 3, 4, 5, 6, 7]
print(f"Length of list: {len(L)}")
#-------------------------------------------------------------------------------------
# 5\ Find Sum Of Elements in an Array
M = [1, 2, 3, 4, 5, 6, 7]
print(f"Sum of elements: {sum(M)}")
#-------------------------------------------------------------------------------------
# 6\ Find Maximum & Minimum Elements in an Array
A = [1, 2, 3, 4, 100, 6, 7]
print(f"Max: {max(A)}, Min: {min(A)}")
#-------------------------------------------------------------------------------------
# 7\ How To Swap First & Last Elements of a List
S = [5, 100, 12, 20, 4, 99]
S[0], S[-1] = S[-1], S[0]
print(f"Swapped first/last: {S}")
#-------------------------------------------------------------------------------------
# 8\ Create a Python program for Student Dictionaries
print("Student Management System")
students = [
    {"name": "Ahmed", "grades": [95, 90, 92]},
    {"name": "Sara", "grades": [85, 70, 75]},
    {"name": "Ali", "grades": [60, 50, 65]}
]
name = input("Enter student name: ")
found = False
for student in students:
    if student["name"].lower() == name.lower():
        found = True
        avg = sum(student["grades"]) / len(student["grades"])
        print(f"Average: {avg:}")
        if avg >= 90:
            print("Excellent !")
        elif 70 <= avg <= 89:
            print("Good job.")
        else:
            print("Needs improvement.")
        break
if not found:
    print("Student not found.")
#-------------------------------------------------------------------------------------------------------
# 9\ Sequence of comma-separated numbers (List & Tuple)
print("Sequence Conversion")
nums_input = input("Enter comma-separated numbers: ")
gen_list = nums_input.split(",")
gen_tuple = tuple(gen_list)
print(f"List: {gen_list}")
print(f"Tuple: {gen_tuple}")
