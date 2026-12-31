##########################################################################
#
#   Q.4 Write a program which accept N numbers from user and store it
#       into List. Accept one another number from user and return
#       frequency of that number from List.
#
##########################################################################

"""
    Input  : Number of elements : 11
             Input Elements     : 13  5  45  7  4  56  5  34  2  5  65
             Element to search  : 5
    Output : 3
"""

##########################################################################
#
# Function Name  : Frequency
# Input          : List of Integers, Integer
# Output         : Integer
# Description    : Accepts a list of numbers and a target number, and
#                  returns the frequency of that number in the list
# Date           : 31/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################
def Frequency(Data,search):
    Frequency = 0

    for i in range(len(Data)):
        if Data[i] == search:
            Frequency = Frequency + 1

    return Frequency


def main():
    Data = []
    Size = 0

    Size = int(input("Enter no of elements : "))

    for i in range(Size):
        No = int(input("enter the elements : "))
        Data.append(No)

    Search = int(input("Enter the search element : "))

    iRet = Frequency(Data,Search)

    print("Frequency of this element is : ",iRet)
    

if __name__ == "__main__":
    main()