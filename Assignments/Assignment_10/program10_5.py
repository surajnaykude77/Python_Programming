##########################################################################
#
#   Q. Write a program which accepts one number and prints all odd
#       numbers till that number.
#
##########################################################################

"""
    Input  : 10
    Output : 1 3 5 7 9
"""

##########################################################################
#
# Function Name  : DisplayOdd
# Input          : Integer
# Output         : None
# Description    : Displays all positive odd numbers up to the given number
# Date           : 22/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def DisplayOdd(No):
    for i in range(1, No + 1, 2):
        print(i, end="\t")
    print()

def main():
    Value = int(input("Enter number : "))

    if Value < 0:
        print("Invalid number")
        return

    DisplayOdd(Value)

if __name__ == "__main__":
    main()