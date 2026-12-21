##########################################################################
#
#   Q. Write a program which accepts one number and prints cube of
#       that number.
#
##########################################################################

"""
    Input  : 5
    Output : 125
"""

##########################################################################
#
# Function Name  : Cube
# Input          : Integer
# Output         : Integer
# Description    : Returns cube of the given number
# Date           : 22/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def Cube(No):
    return No * No * No

def main():
    Value = int(input("Enter number : "))
    Ret = Cube(Value)

    print("Cube of ",Value,"is : ",Ret)

if __name__ == "__main__":
    main()