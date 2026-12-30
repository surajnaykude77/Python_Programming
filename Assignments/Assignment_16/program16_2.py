##########################################################################
#
#   Q.2 Write a program which contains one function named as ChkNum()
#       which accept one parameter as number. If number is even then it
#       should display "Even number" otherwise display "Odd number" on
#       console.
#
##########################################################################

"""
    Input  : 11
    Output : Odd Number

    Input  : 8
    Output : Even Number
"""

##########################################################################
#
# Function Name  : ChkNum
# Input          : Integer
# Output         : None
# Description    : Checks whether the given number is even or odd and
#                  displays the result on console
# Date           : 30/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def ChkNum(Number):
    if Number % 2 == 0:
        return True

    else:
        return False

def main():
    Value = int(input("Enter the number : "))

    if Value < 0:
        Value = -Value

    iRet = ChkNum(Value)

    if iRet:
        print("Even number")

    else :
        print("Odd number")

if __name__ == "__main__":
    main()