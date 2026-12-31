##########################################################################
#
#   Q.1 Write a program which accept N numbers from user and store it
#       into List. Return addition of all elements from that List.
#
##########################################################################

"""
    Input  : Number of elements : 6
             Input Elements     : 13  5  45  7  4  56
    Output : 130
"""

##########################################################################
#
# Function Name  : Addition
# Input          : List of Integers
# Output         : Integer
# Description    : Accepts a list of numbers and returns the addition of
#                  all elements from that list
# Date           : 31/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def Addition(Data):
    sum = 0

    for i in range(len(Data)):
        sum = sum + Data[i]

    return sum


def main():
    Data = []
    Size = 0

    Size = int(input("Enter no of elements : "))

    for i in range(Size):
        No = int(input("enter the elements : "))
        Data.append(No)

    iRet = Addition(Data)

    print("Addition is : ",iRet)
    

if __name__ == "__main__":
    main()