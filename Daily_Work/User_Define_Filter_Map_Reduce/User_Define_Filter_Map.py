
def CheckEven(No):
    return(No % 2 == 0)

def Increment(No):
    return No+1

def filterX(Task,elements):
    Result = []

    for No in elements:
        Ret = Task(No)

        if(Ret == True):
            Result.append(No)

    return Result

def mapX(Task,Elements):
    Result = []

    for No in Elements:
        Ret = Task(No)
        Result.append(Ret)

    return Result

def main():
    Data = [1,2,3,4,5,6]
    print("Import data",Data)

    fData = list(filterX(CheckEven,Data))

    print("Data after filter",fData)

    mData = list(mapX(Increment,fData))
    print("Data after map :",mData)

if(__name__ == "__main__"):
    main()