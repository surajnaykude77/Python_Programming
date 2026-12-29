##########################################################################
#
#   Q.2 Write a lambda function which accepts one number and returns
#       cube of that number.
#
##########################################################################

"""
    Input  : 3
    Output : 27
"""

##########################################################################
#
# Function Name  : Cube
# Input          : Integer
# Output         : Integer
# Description    : Accepts one number and returns its cube using a
#                  lambda function
# Date           : 29/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

Cube = lambda A : (A*A*A)

def main():

    Value = int(input("enter the number : "))

    if(Value < 0):
        Value = -Value

    iRet = Cube(Value)

    print("Cube of",Value,"is :",iRet)

if __name__ == "__main__":
    main()