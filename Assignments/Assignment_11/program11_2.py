##########################################################################
#
#   Q. Write a program which accepts one number and prints count of
#       digits in that number.
#
##########################################################################

"""
    Input  : 7521
    Output : Count of digits in 7521 is : 4
"""

##########################################################################
#
# Function Name  : CountDigits
# Input          : Integer
# Output         : Integer
# Description    : Returns total number of digits in the given number
# Date           : 24/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def CountDigits(No):
    Count = 0

    if No == 0:
        return 1

    if No < 0:
        No = -No

    while No != 0:
        Count = Count + 1
        No = No // 10

    return Count

def main():
    Value = int(input("Enter number : "))

    Ret = CountDigits(Value)

    print("Count of digits in", Value, "is :", Ret)

if __name__ == "__main__":
    main()