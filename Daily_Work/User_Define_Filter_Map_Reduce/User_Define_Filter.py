
def CheckEven(No):
    return(No % 2 == 0)

def filterX(Task,elements):
    Result = []

    for No in elements:
        Ret = Task(No)

        if(Ret == True):
            Result.append(No)

    return Result

def main():
    Data = [1,2,3,4,5,6]
    print("Import data",Data)

    fData = list(filterX(CheckEven,Data))

    print("Data after filter",fData)

if(__name__ == "__main__"):
    main()