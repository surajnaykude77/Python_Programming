import threading


def Demo():
    print("INside Demo ",threading.get_ident())

def Hello():
    print("INside Hello ",threading.get_ident())


def main():
    print("INside main ",threading.get_ident())

    t1 = threading.Thread(target=Demo)
    t2 = threading.Thread(target=Hello)

    t1.start()
    t2.start()

    
if __name__ == "__main__":
    main()