##########################################################################
#
#   Q.6 Write a lambda function using reduce() which accepts a list of
#       numbers and returns the minimum element.
#
##########################################################################

"""
    Input  : [10, 45, 23, 5, 12]
    Output : 5
"""

##########################################################################
#
# Function Name  : Minimum
# Input          : List of Integers
# Output         : Integer
# Description    : Accepts a list of numbers and returns the minimum
#                  element using reduce() and a lambda function
# Date           : 29/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

from functools import reduce

Minimum = lambda A, B : A if A < B else B

def main():

    data = [10, 45, 23, 5, 12]

    Rdata = reduce(Minimum,data)

    print("Minimum elements is : ",Rdata)

if __name__ == "__main__":
    main()