import time
import multiprocessing

def sumEven(No):

    print("SumEven thread started")
    sum = 0

    for i in range(2,No,2):
        sum = sum + i

    print("Sum of even elements :",sum)

    

def sumOdd(No):

    print("Sumodd thread started")

    sum = 0

    for i in range(1,No,2):
        sum = sum + i

    print("Sum of Odd elements :",sum)

def main():

    print("Main thread started")

    Start_Time = time.perf_counter()

    t1 = multiprocessing.process(target=sumEven,args=(90000000,))
    t2 = multiprocessing.process(target=sumOdd,args=(90000000,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    End_Time = time.perf_counter()

    print(f"Time required :{End_Time - Start_Time : .4f}")

    print("Main thread terminated")


if __name__ == "__main__":
    main()