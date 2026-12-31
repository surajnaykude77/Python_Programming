##########################################################################
#
#   Q.9 Write a program which accepts number from user and returns number
#       of digits in that number.
#
##########################################################################

"""
    Input  : 5187934
    Output : 7
"""

##########################################################################
#
# Function Name  : CountDigits
# Input          : Integer
# Output         : Integer
# Description    : Returns total number of digits in the given number
# Date           : 31/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def CountDigits(No):

    if No == 0:
        return 1

    Digitcount = 0

    while No != 0:
        No = No // 10
        Digitcount = Digitcount + 1

    return Digitcount

def main():
    Value = int(input("Enter a number: "))

    if Value < 0:
        Value = -Value
        
    iRet = CountDigits(Value)

    print("Total digits are : ",iRet)

if __name__ == "__main__":
    main()