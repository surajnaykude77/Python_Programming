import time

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

    Start_Time = time.perf_counter()

    sumEven(900000000)
    sumOdd(900000000)

    End_Time = time.perf_counter()

    print(f"Time required :{End_Time - Start_Time : .4f}")


if __name__ == "__main__":
    main()