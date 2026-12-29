##########################################################################
#
#   Q.5 Write a lambda function using reduce() which accepts a list of
#       numbers and returns the maximum element.
#
##########################################################################

"""
    Input  : [10, 45, 23, 89, 12]
    Output : 89
"""

##########################################################################
#
# Function Name  : Maximum
# Input          : List of Integers
# Output         : Integer
# Description    : Accepts a list of numbers and returns the maximum
#                  element using reduce() and a lambda function
# Date           : 29/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

from functools import reduce

Maximum = lambda A, B : A if A > B else B

def main():

    data = [10, 45, 23, 89, 12]

    Rdata = reduce(Maximum,data)

    print("Maximum elements is : ",Rdata)

if __name__ == "__main__":
    main()