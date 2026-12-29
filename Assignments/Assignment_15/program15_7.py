##########################################################################
#
#   Q.7 Write a lambda function using filter() which accepts a list of
#       strings and returns a list of strings having length greater
#       than 5.
#
##########################################################################

"""
    Input  : ["apple", "banana", "cat", "python", "java", "coding"]
    Output : ["banana", "python", "coding"]
"""

##########################################################################
#
# Function Name  : FilterStrings
# Input          : List of Strings
# Output         : List of Strings
# Description    : Accepts a list of strings and returns strings having
#                  length greater than 5 using filter() and a lambda
#                  function
# Date           : 29/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

FilterStrings = lambda word : len(word) > 5

def main():
    Data = ["apple", "banana", "cat", "python", "java", "coding"]

    print("Input data :", Data)

    fData = list(filter(FilterStrings, Data))

    print("Data after filter :", fData)

if __name__ == "__main__":
    main()