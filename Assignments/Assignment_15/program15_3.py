##########################################################################
#
#   Q.3 Write a lambda function using filter() which accepts a list of
#       numbers and returns a list of odd numbers.
#
##########################################################################

"""
    Input  : [1, 2, 3, 4, 5, 6]
    Output : [1, 3, 5]
"""

##########################################################################
#
# Function Name  : FilterOdd
# Input          : List of Integers
# Output         : List of Integers
# Description    : Accepts a list of numbers and returns a list of odd
#                  numbers using filter() and a lambda function
# Date           : 29/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

FilterOdd = lambda No : (No % 2 != 0)

def main():

    data = [1,2,3,4,5,6]

    Fdata = list(filter(FilterOdd,data))

    print("List of odd numbers : ",Fdata)

if __name__ == "__main__":
    main()