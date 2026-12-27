import time
import multiprocessing

def Sumcube(No):

    sum = 0

    for i in range(1,No+1,1):
        sum = sum + (i**3)

    return sum

def main():

    Start_time = time.perf_counter()

    Data = [10000000,20000000,30000000,40000000]

    result = []

    pobj = multiprocessing.Pool()

    result = pobj.map(Sumcube,Data)
    pobj.close()

    pobj.join()

    print(result)

    End_time = time.perf_counter()

    print(f"required time is : {End_time - Start_time:.4f}")


if __name__ == "__main__":
    main()