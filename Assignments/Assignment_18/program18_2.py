##########################################################################
#
#   Q.2 Write a program which accept N numbers from user and store it
#       into List. Return Maximum number from that List.
#
##########################################################################

"""
    Input  : Number of elements : 7
             Input Elements     : 13  5  45  7  4  56  34
    Output : 56
"""

##########################################################################
#
# Function Name  : Maximum
# Input          : List of Integers
# Output         : Integer
# Description    : Accepts a list of numbers and returns the maximum
#                  element from that list
# Date           : 31/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################
def Maximum(Data):
    Max = Data[0]

    for i in range(len(Data)):
        if Data[i] > Max:
            Max = Data[i]

    return Max


def main():
    Data = []
    Size = 0

    Size = int(input("Enter no of elements : "))

    for i in range(Size):
        No = int(input("enter the elements : "))
        Data.append(No)

    iRet = Maximum(Data)

    print("max element in list is : ",iRet)
    

if __name__ == "__main__":
    main()