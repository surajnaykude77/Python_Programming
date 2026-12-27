def sumEven(No):
    sum = 0

    for i in range(2,No,2):
        sum = sum + i

    print("Sum of even elements :",sum)
    

def sumOdd(No):
    sum = 0

    for i in range(1,No,2):
        sum = sum + i

    print("Sum of Odd elements :",sum)

def main():

    sumEven(900000000)
    sumOdd(900000000)

if __name__ == "__main__":
    main()