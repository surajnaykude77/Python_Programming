##########################################################################
#
#   Q.1 Write a lambda function which accepts one number and returns
#       square of that number.
#
##########################################################################

"""
    Input  : 5
    Output : 25
"""

##########################################################################
#
# Function Name  : Square
# Input          : Integer
# Output         : Integer
# Description    : Accepts one number and returns its square using a
#                  lambda function
# Date           : 29/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

Square = lambda A : (A*A)

def main():

    Value = int(input("enter the number : "))

    if(Value < 0):
        Value = -Value

    iRet = Square(Value)

    print("square of",Value,"is :",iRet)

if __name__ == "__main__":
    main()