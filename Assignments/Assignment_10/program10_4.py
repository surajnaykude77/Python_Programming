##########################################################################
#
#   Q. Write a program which accepts one number and prints all even
#       numbers till that number.
#
##########################################################################

"""
    Input  : 10
    Output : 2 4 6 8 10
"""

##########################################################################
#
# Function Name  : DisplayEven
# Input          : Integer
# Output         : None
# Description    : Displays all positive even numbers up to the given number
# Date           : 22/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def DisplayEven(No):
    for i in range(2, No + 1, 2):
        print(i, end="\t")
    print()

def main():
    Value = int(input("Enter number : "))

    if Value < 2:
        print("No positive even numbers in this range")
        return

    DisplayEven(Value)

if __name__ == "__main__":
    main()