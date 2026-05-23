def least_squares_fit(x, y, degree):
    """
    Solve least squares polynomial fit manually
    Returns coefficients [a0, a1, ..., am]
    """
    n = len(x)
    m = degree
    
    # Build matrix A (Vandermonde)
    A = []
    for i in range(n):
        row = []
        for j in range(m + 1):
            row.append(x[i] ** j)
        A.append(row)
    
    # Build normal equations: A^T * A * coeff = A^T * y
    # Step 1: Compute A^T * A
    AtA = []
    for i in range(m + 1):
        row = []
        for j in range(m + 1):
            total = 0
            for k in range(n):
                total += A[k][i] * A[k][j]
            row.append(total)
        AtA.append(row)
    
    # Step 2: Compute A^T * y
    Aty = []
    for i in range(m + 1):
        total = 0
        for k in range(n):
            total += A[k][i] * y[k]
        Aty.append(total)
    
    # Step 3: Solve using Gaussian elimination
    coefficients = gaussian_elimination(AtA, Aty)
    
    return coefficients

def gaussian_elimination(A, b):
    """Solve linear system Ax = b using Gaussian elimination with partial pivoting"""
    n = len(A)
    # Create augmented matrix
    Aug = [A[i][:] + [b[i]] for i in range(n)]
    
    # Forward elimination
    for i in range(n):
        # Partial pivoting
        max_row = i
        max_val = abs(Aug[i][i])
        for k in range(i + 1, n):
            if abs(Aug[k][i]) > max_val:
                max_val = abs(Aug[k][i])
                max_row = k
        
        # Swap rows
        Aug[i], Aug[max_row] = Aug[max_row], Aug[i]
        
        # Make diagonal 1 (optional, keep as is for elimination)
        for k in range(i + 1, n):
            factor = Aug[k][i] / Aug[i][i]
            for j in range(i, n + 1):
                Aug[k][j] -= factor * Aug[i][j]
    
    # Back substitution
    x = [0] * n
    for i in range(n - 1, -1, -1):
        total = 0
        for j in range(i + 1, n):
            total += Aug[i][j] * x[j]
        x[i] = (Aug[i][n] - total) / Aug[i][i]
    
    return x

def predict(coefficients, x):
    """Evaluate polynomial at x"""
    result = 0
    for i, coef in enumerate(coefficients):
        result += coef * (x ** i)
    return result