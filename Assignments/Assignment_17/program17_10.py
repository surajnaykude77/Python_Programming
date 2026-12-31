##########################################################################
#
#   Q.10 Write a program which accepts number from user and returns
#        addition of digits in that number.
#
##########################################################################

"""
    Input  : 5187934
    Output : 37
"""

##########################################################################
#
# Function Name  : SumDigits
# Input          : Integer
# Output         : Integer
# Description    : Returns addition of all digits in the given number
# Date           : 31/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def SumDigits(No):
    Digitsum = 0

    while No != 0:
        Digit = No % 10
        Digitsum = Digitsum + Digit
        No = No // 10

    return Digitsum

def main():
    Value = int(input("Enter a number: "))

    if Value < 0:
        Value = -Value
        
    iRet = SumDigits(Value)

    print("Total digits are : ",iRet)

if __name__ == "__main__":
    main()