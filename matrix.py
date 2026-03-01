import multiprocessing

def hitung_baris(args):
    A, B, i = args
    hasil = []
    for j in range(len(B[0])):
        jumlah = sum(A[i][k] * B[k][j] for k in range(len(B)))
        hasil.append(jumlah)
    return hasil

def matrix_parallel(A, B):
    with multiprocessing.Pool() as pool:
        return pool.map(hitung_baris, [(A, B, i) for i in range(len(A))])

if __name__ == "__main__":
    A = [[1,2],[3,4]]
    B = [[5,6],[7,8]]

    C = matrix_parallel(A,B)
    print("Hasil:", C)