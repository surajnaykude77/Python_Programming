##########################################################################
#
#   Q.3 Write a program which contains one function named as Add() which
#       accepts two numbers from user and return addition of that two
#       numbers.
#
##########################################################################

"""
    Input  : 11, 5
    Output : 16
"""

##########################################################################
#
# Function Name  : Add
# Input          : Integer, Integer
# Output         : Integer
# Description    : Accepts two numbers and returns their addition
# Date           : 30/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def Add(No1,No2):
    Ans = 0

    Ans = No1 + No2

    return Ans

def main():
    Value1 = int(input("Enter the first number : "))
    Value2 = int(input("Enter the second number : "))

    iRet = Add(Value1,Value2)

    print("Addition is : ",iRet)

if __name__ == "__main__":
    main()