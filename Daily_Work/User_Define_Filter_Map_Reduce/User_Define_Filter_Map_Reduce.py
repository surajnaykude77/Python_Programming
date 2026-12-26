
def CheckEven(No):
    return(No % 2 == 0)

def Increment(No):
    return No+1

def Addition(A,B):
    return A+B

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
    # [3,5,7,9]
def reduceX(Task,Element):
    Ret = 0

    for No in Element:
        Ret = Task(Ret,No)

    return Ret

def main():
    Data = [1,2,3,4,5,6,7,8,9]
    print("Import data",Data)

    fData = list(filterX(CheckEven,Data))   #2,4,6,8,

    print("Data after filter",fData)

    mData = list(mapX(Increment,fData)) # 3,5,7,9
    print("Data after map :",mData)

    rData = reduceX(Addition,mData)
    print("Data after Reduce :",rData)

if(__name__ == "__main__"):
    main()