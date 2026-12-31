##########################################################################
#
#   Q.2 Write a program which accepts one number and displays below
#       pattern.
#
##########################################################################

"""
    Input  : 5
    Output : *  *  *  *  *
             *  *  *  *  *
             *  *  *  *  *
             *  *  *  *  *
             *  *  *  *  *
"""

##########################################################################
#
# Function Name  : DisplayPattern
# Input          : Integer
# Output         : None
# Description    : Displays an N x N square pattern of "*" symbols
# Date           : 31/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def DisplayPattern(No):
    for i in range(No):
        for j in range(No):
            print("*", end="  ")
        print()

def main():
    Value = int(input("Enter a number: "))
    DisplayPattern(Value)

if __name__ == "__main__":
    main()