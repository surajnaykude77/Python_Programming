
##########################################################################
#
#   Q.5 Write a program which accept N numbers from user and store it
#       into List. Return addition of all prime numbers from that List.
#       Main python file accepts N numbers from user and pass each
#       number to ChkPrime() function which is part of our user defined
#       module named as MarvellousNum. Name of the function from main
#       python file should be ListPrime().
#
##########################################################################

"""
    Input  : Number of elements : 11
             Input Elements     : 13  5  45  7  4  56  10  34  2  5  8
    Output : 32    (13 + 5 + 7 + 2 + 5)
"""

##########################################################################
#
# Function Name  : ListPrime
# Input          : List of Integers
# Output         : Integer
# Description    : Calls ChkPrime() from MarvellousNum for each element
#                  and returns the addition of all prime numbers in the
#                  list
# Date           : 31/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

import MarvellousNum

def ListPrime(Data):
    iSum = 0

    for i in range(len(Data)):
        if MarvellousNum.ChkPrime(Data[i]):
            iSum = iSum + Data[i]

    return iSum


def main():
    Data = []
    Size = int(input("Enter no of elements : "))

    if Size <= 0:
        print("Invalid size")
        return

    for i in range(Size):
        No = int(input("Enter the element : "))
        Data.append(No)

    iRet = ListPrime(Data)

    print("Addition of prime numbers is : ", iRet)


if __name__ == "__main__":
    main()