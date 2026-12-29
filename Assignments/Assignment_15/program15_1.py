##########################################################################
#
#   Q.1 Write a lambda function using map() which accepts a list of
#       numbers and returns a list of squares of each number.
#
##########################################################################

"""
    Input  : [1, 2, 3, 4, 5]
    Output : [1, 4, 9, 16, 25]
"""

##########################################################################
#
# Function Name  : SquareList
# Input          : List of Integers
# Output         : List of Integers
# Description    : Accepts a list of numbers and returns a list of their
#                  squares using map() and a lambda function
# Date           : 29/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

SquareList = lambda No : (No*No)

def main():

    data = [1,2,3,4,5]

    Mdata = list(map(SquareList,data))

    print("List of square of each number : ",Mdata)

if __name__ == "__main__":
    main()