import threading

def main():
    print("INside main ",threading.get_ident())

if __name__ == "__main__":
    main()