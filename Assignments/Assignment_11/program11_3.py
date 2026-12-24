##########################################################################
#
#   Q. Write a program which accepts one number and prints sum of digits.
#
##########################################################################

"""
    Input  : 123
    Output : Sum of digits of 123 is : 6
"""

##########################################################################
#
# Function Name  : SumDigits
# Input          : Integer
# Output         : Integer
# Description    : Returns sum of digits of the given number
# Date           : 24/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def SumDigits(No):
    Digit = 0
    Total = 0

    if No < 0:
        No = -No

    while No != 0:
        Digit = No % 10
        Total = Total + Digit
        No = No // 10

    return Total

def main():
    Value = int(input("Enter number : "))

    Ret = SumDigits(Value)

    print("Sum of digits of", Value, "is :", Ret)

if __name__ == "__main__":
    main()