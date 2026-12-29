##########################################################################
#
#   Q.4 Write a lambda function using reduce() which accepts a list of
#       numbers and returns the addition of all elements.
#
##########################################################################

"""
    Input  : [1, 2, 3, 4, 5]
    Output : 15
"""
from functools import reduce

##########################################################################
#
# Function Name  : Addition
# Input          : List of Integers
# Output         : Integer
# Description    : Accepts a list of numbers and returns the addition of
#                  all elements using reduce() and a lambda function
# Date           : 29/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################
Addition = lambda No1,No2 : (No1 + No2)

def main():

    data = [1,2,3,4,5]

    Rdata = reduce(Addition,data)

    print("addition of all elements : ",Rdata)

if __name__ == "__main__":
    main()