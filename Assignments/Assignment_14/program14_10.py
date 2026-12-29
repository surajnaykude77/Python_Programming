##########################################################################
#
#   Q.10 Write a lambda function which accepts three numbers and returns
#        largest number.
#
##########################################################################

"""
    Input  : 12, 45, 29
    Output : 45
"""

##########################################################################
#
# Function Name  : Largest
# Input          : Integer, Integer, Integer
# Output         : Integer
# Description    : Accepts three numbers and returns the largest number
#                  using a lambda function
# Date           : 29/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

Largest = lambda No1, No2, No3 : max(No1,No2,No3)

def main():

    Value1 = int(input("enter the first number : "))
    Value2 = int(input("enter the second number : "))
    Value3 = int(input("enter the third number : "))

    iRet = Largest(Value1,Value2,Value3)

    print("largest Number is : ",iRet)


if __name__ == "__main__":
    main()