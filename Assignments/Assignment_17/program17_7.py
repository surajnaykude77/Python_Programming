##########################################################################
#
#   Q.7 Write a program which accepts one number and displays below
#       pattern.
#
##########################################################################

"""
    Input  : 5
    Output : 1  2  3  4  5
             1  2  3  4  5
             1  2  3  4  5
             1  2  3  4  5
             1  2  3  4  5
"""

##########################################################################
#
# Function Name  : DisplayPattern
# Input          : Integer
# Output         : None
# Description    : Displays N rows containing numbers from 1 to N
# Date           : 31/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def DisplayPattern(No):
    for i in range(1,No+1,1):
        for j in range(1,No+1,1):
            print(j, end="  ")
        print()

def main():
    Value = int(input("Enter a number: "))

    if Value < 0:
        Value = -Value
        
    DisplayPattern(Value)

if __name__ == "__main__":
    main()