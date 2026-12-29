##########################################################################
#
#   Q.9 Write a lambda function using reduce() which accepts a list of
#       numbers and returns the product of all elements.
#
##########################################################################

"""
    Input  : [1, 2, 3, 4, 5]
    Output : 120
"""

##########################################################################
#
# Function Name  : Multiply
# Input          : Two Integers
# Output         : Integer
# Description    : Returns the product of two numbers (passed to reduce())
# Date           : 29/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

from functools import reduce

Multiply = lambda A, B : A * B

def main():
    Data = [1, 2, 3, 4, 5]

    print("Input data :", Data)

    rData = reduce(Multiply, Data)

    print("Data after reduce :", rData)

if __name__ == "__main__":
    main()