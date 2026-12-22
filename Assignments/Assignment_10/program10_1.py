##########################################################################
#
#   Q. Write a program which accepts one number and prints multiplication
#       table of that number.
#
##########################################################################

"""
    Input  : 4
    Output : 4 8 12 16 20 24 28 32 36 40
"""

##########################################################################
#
# Function Name  : DisplayTable
# Input          : Integer
# Output         : None
# Description    : Displays multiplication table of the given number
# Date           : 22/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def DisplayTable(No):
    for i in range(1, 11):
        print(No * i)
        print()

def main():
    Value = int(input("Enter number : "))
    DisplayTable(Value)

if __name__ == "__main__":
    main()