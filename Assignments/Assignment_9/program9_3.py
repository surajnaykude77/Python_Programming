##########################################################################
#
#   Q. Write a program which accepts one number and prints square of
#       that number.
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
# Description    : Returns square of the given number
# Date           : 22/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def Square(No):
    return No * No

def main():
    Value = int(input("Enter number : "))
    Ret = Square(Value)

    print("square of ",Value,"is : ",Ret)

if __name__ == "__main__":
    main()