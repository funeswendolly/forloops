# --------------------------------------------------------------
# For Loops Student Activity — Multiplication Grid Game
# Topic: nested for loops, input validation, formatted output
# Instructions: Follow each TODO. Run the file often to test.
# Target: Produce a readable n x n multiplication table.
# --------------------------------------------------------------

# ✅ Example of the final goal (for n = 4):
#   x |  1  2  3  4
#  ---+-------------
#   1 |  1  2  3  4
#   2 |  2  4  6  8
#   3 |  3  6  9 12
#   4 |  4  8 12 16


n = int(input("Enter a positive integer for table size: "))

print("---+" + n * "-")

# 4) Nested loops for the grid
# TODO 3: Outer loop: for each row in 1..n, print the row label in a fixed width.
#         Then inner loop: for each col in 1..n, print row*col right-aligned.
#         Keep each row on one line, then print a newline.
#         (Hint: use end="" to control line breaks
# Example for n=4, the second line should start with "  2 |" then values.

#input validation
while True:
    try:
        n = int(input("Enter a positive integer for table size: "))
        if n > 0:
            break
        else:
            print("please a number greater than 0")
    except ValueError:
          print("please enter a positive integer")

#header
    print("\n x |", end="")
    for col in range(1,n+1):
        print("---+" + n * "-")

#TODO3
    for row in range (1,n+1):
     print(row, "|", end="")
     for col in range(1,n+1):
         print(row *col, "|", end="")

         print()
    print("\nGrid Complete")