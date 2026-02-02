def manual_matrix_vector_multiply():
    
    matrix_A = [
        [2, 3, 4],
        [1, 0, 5],
        [3, 1, 4]
    ]

    vector = [1, 2, 3]

    result = [0, 0, 0]

    print("กำลังคำนวณพื้นที่....")

    for i in range(len(matrix_A)):

        for j in range(len(vector)):

            result[i] += matrix_A[i][j] * vector[j]

            print(f" แถว {i} หลัก {j}: {matrix_A[i][j]} * {vector[j]} = {matrix_A[i][j] * vector[j]}")
    
    print(f"\nผลลัพธ์สุดท้าย (Vector y): {result}")

manual_matrix_vector_multiply()
