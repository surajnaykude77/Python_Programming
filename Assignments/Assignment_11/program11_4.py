##########################################################################
#
#   Q. Write a program which accepts one number and prints reverse of
#       that number.
#
##########################################################################

"""
    Input  : 123
    Output : Reverse of 123 is : 321
"""

##########################################################################
#
# Function Name  : ReverseNumber
# Input          : Integer
# Output         : Integer
# Description    : Returns reverse of the given number
# Date           : 24/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def ReverseNumber(No):
    Digit = 0
    Rev = 0
    IsNegative = False

    if No < 0:
        IsNegative = True
        No = -No

    while No != 0:
        Digit = No % 10
        Rev = (Rev * 10) + Digit
        No = No // 10

    if IsNegative == True:
        Rev = -Rev

    return Rev

def main():
    Value = int(input("Enter number : "))

    Ret = ReverseNumber(Value)

    print("Reverse of", Value, "is :", Ret)

if __name__ == "__main__":
    main()