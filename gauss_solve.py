def combiner(L, P, col):
    return [P[col] * L[j] - L[col] * P[j] for j in range(len(L))]


def elimination(A) :
    m = len(A)

    for c in range(m):
        for r in range(c + 1, m):
            A[r] = combiner(A[r], A[c], c)
    return A

def remontee(A) :
    m = len(A)
    x = [0] * m
    for i in range(m - 1, -1, -1):
        total = A[i][m]
        for j in range(i+1, m) :
            total -= A[i][j] * x[j]
        x[i] = total/A[i][i]
    return x

def gauss(A) :
    A = elimination(A)
    return remontee(A)

A = [[1,2,1,9],[2,3,1,8],[1,1,2,10]]

print(gauss(A))
