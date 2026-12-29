##########################################################################
#
#   Q.8 Write a lambda function using filter() which accepts a list of
#       numbers and returns a list of numbers divisible by both 3 and 5.
#
##########################################################################

"""
    Input  : [10, 15, 20, 30, 33, 45, 50]
    Output : [15, 30, 45]
"""

##########################################################################
#
# Function Name  : FilterDivisibleBy3And5
# Input          : List of Integers
# Output         : List of Integers
# Description    : Accepts a list of numbers and returns numbers divisible
#                  by both 3 and 5 using filter() and a lambda function
# Date           : 29/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

FilterDivisibleBy3And5 = lambda No : (No % 3 == 0) and (No % 5 == 0)

def main():

    data = [10, 15, 20, 30, 33, 45, 50]
   
    fData = list(filter(FilterDivisibleBy3And5, data))
     
    print("Data after filter :", fData)


if __name__ == "__main__":
    main()