##########################################################################
#
#   Q.3 Write a program which accept N numbers from user and store it
#       into List. Return Minimum number from that List.
#
##########################################################################

"""
    Input  : Number of elements : 4
             Input Elements     : 13  5  45  7
    Output : 5
"""

##########################################################################
#
# Function Name  : Minimum
# Input          : List of Integers
# Output         : Integer
# Description    : Accepts a list of numbers and returns the minimum
#                  element from that list
# Date           : 31/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def Minimum(Data):
    Max = Data[0]

    for i in range(len(Data)):
        if Data[i] < Max:
            Max = Data[i]

    return Max


def main():
    Data = []
    Size = 0

    Size = int(input("Enter no of elements : "))

    for i in range(Size):
        No = int(input("enter the elements : "))
        Data.append(No)

    iRet = Minimum(Data)

    print("Minimum element in list is : ",iRet)
    

if __name__ == "__main__":
    main()