##########################################################################
#
#   Q. Write a program which accepts two numbers and prints addition,
#       subtraction, multiplication and division.
#
##########################################################################

"""
    Input  : 10, 5
    Output : Addition : 15
             Subtraction : 5
             Multiplication : 50
             Division : 2.0
"""

##########################################################################
#
# Function Name  : Addition
# Input          : Integer, Integer
# Output         : Integer
# Description    : Returns addition of two numbers
# Date           : 25/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def Addition(iNo1, iNo2):
    iAns = 0
    iAns = iNo1 + iNo2
    return iAns

##########################################################################
#
# Function Name  : Subtraction
# Input          : Integer, Integer
# Output         : Integer
# Description    : Returns subtraction of two numbers
# Date           : 25/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def Subtraction(iNo1, iNo2):
    iAns = 0
    iAns = iNo1 - iNo2
    return iAns

##########################################################################
#
# Function Name  : Multiplication
# Input          : Integer, Integer
# Output         : Integer
# Description    : Returns multiplication of two numbers
# Date           : 25/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def Multiplication(iNo1, iNo2):
    iAns = 0
    iAns = iNo1 * iNo2
    return iAns

##########################################################################
#
# Function Name  : Division
# Input          : Integer, Integer
# Output         : Float
# Description    : Returns division of two numbers
# Date           : 25/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def Division(iNo1, iNo2):
    fAns = 0.0
    fAns = iNo1 / iNo2
    return fAns

def main():
    iValue1 = 0
    iValue2 = 0
    iRet = 0
    fRet = 0.0

    iValue1 = int(input("Enter first number : "))
    iValue2 = int(input("Enter second number : "))

    iRet = Addition(iValue1, iValue2)
    print("Addition :", iRet)

    iRet = Subtraction(iValue1, iValue2)
    print("Subtraction :", iRet)

    iRet = Multiplication(iValue1, iValue2)
    print("Multiplication :", iRet)

    if iValue2 == 0:
        print("Division : Cannot divide by zero")
    else:
        fRet = Division(iValue1, iValue2)
        print("Division :", fRet)

if __name__ == "__main__":
    main()