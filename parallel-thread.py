import threading

def is_prime(n):
    if n < 2:
        return
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return
    print(n, "prima")

def worker(start, end):
    for i in range(start, end):
        is_prime(i)

if __name__ == "__main__":
    t1 = threading.Thread(target=worker, args=(1,50))
    t2 = threading.Thread(target=worker, args=(50,100))

    t1.start()
    t2.start()

    t1.join()
    t2.join()