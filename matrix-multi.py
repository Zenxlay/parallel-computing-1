import multiprocessing

def tambah(args):
    A, B = args
    return [[A[i][j] + B[i][j] for j in range(len(A))] for i in range(len(A))]

def kali(args):
    A, B = args
    return [[sum(A[i][k]*B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]

def transpose(A):
    return list(zip(*A))

if __name__ == "__main__":
    A = [[1,2],[3,4]]
    B = [[5,6],[7,8]]

    with multiprocessing.Pool() as pool:
        hasil = pool.starmap(
            lambda f,a,b=None: f(a,b) if b else f(a),
            [(tambah,A,B),(kali,A,B),(transpose,A,None)]
        )

    print("Addition:", hasil[0])
    print("Multiplication:", hasil[1])
    print("Transpose:", hasil[2])