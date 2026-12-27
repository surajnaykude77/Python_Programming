import os
import multiprocessing

def sumEven():

    print("SumEven process started with PID",os.getpid)
    print("PID of parent of sumeven is :",os.getppid())


def sumOdd():

    print("sumodd process started with PID",os.getpid)
    print("PID of parent of sumodd is :",os.getppid())

def main():

    print("Main process started with PID:",os.getpid())
    print("PID of parent process of main process is :",os.getppid())

    t1 = multiprocessing.process(target=sumEven)
    t2 = multiprocessing.process(target=sumOdd)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Main process terminated")


if __name__ == "__main__":
    main()