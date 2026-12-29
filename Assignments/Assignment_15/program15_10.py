##########################################################################
#
#   Q.10 Write a lambda function using filter() which accepts a list of
#        numbers and returns the count of even numbers.
#
##########################################################################

"""
    Input  : [1, 2, 3, 4, 5, 6, 8]
    Output : 4
"""

##########################################################################
#
# Function Name  : CheckEven
# Input          : Integer
# Output         : Boolean
# Description    : Returns True if a number is even (passed to filter())
# Date           : 29/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

CheckEven = lambda No : No % 2 == 0

def main():
    Data = [1, 2, 3, 4, 5, 6, 8]

    print("Input data :", Data)

    fData = list(filter(CheckEven, Data))

    print("Data after filter :", fData)

    print("Count of even numbers :", len(fData))

if __name__ == "__main__":
    main()