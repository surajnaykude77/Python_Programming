##########################################################################
#
#   Q. Write a program which accepts length and width of rectangle and
#       prints area.
#
##########################################################################

"""
    Input  : 5, 4
    Output : Area of rectangle is : 20.0
"""

##########################################################################
#
# Function Name  : AreaOfRectangle
# Input          : Float, Float
# Output         : Float
# Description    : Returns area of rectangle using length and width
# Date           : 25/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def AreaOfRectangle(fLength, fWidth):
    fArea = 0.0
    fArea = fLength * fWidth
    return fArea

def main():
    fLength = 0.0
    fWidth = 0.0
    fRet = 0.0

    fLength = float(input("Enter length of rectangle : "))
    fWidth = float(input("Enter width of rectangle : "))

    if (fLength <= 0.0) or (fWidth <= 0.0):
        print("Invalid input")
        return

    fRet = AreaOfRectangle(fLength, fWidth)

    print("Area of rectangle is :", fRet)

if __name__ == "__main__":
    main()