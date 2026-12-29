##########################################################################
#
#   Q.2 Write a lambda function using filter() which accepts a list of
#       numbers and returns a list of even numbers.
#
##########################################################################

"""
    Input  : [1, 2, 3, 4, 5, 6]
    Output : [2, 4, 6]
"""

##########################################################################
#
# Function Name  : FilterEven
# Input          : List of Integers
# Output         : List of Integers
# Description    : Accepts a list of numbers and returns a list of even
#                  numbers using filter() and a lambda function
# Date           : 29/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

FilterEven = lambda No : (No % 2 == 0)

def main():

    data = [1,2,3,4,5,6]

    Fdata = list(filter(FilterEven,data))

    print("List of even numbers : ",Fdata)

if __name__ == "__main__":
    main()