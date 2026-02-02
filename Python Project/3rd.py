# Create a "Matrix Operations Tool" using Python and the NumPy library. The application should
# allow users to input matrices and perform operations like addition, subtraction,
# multiplication, transpose, and determinant calculation. Include an interactive interface to
# display results in a structured format.


import numpy as np

def input_matrix(name):
    rows = int(input(f"Enter number of rows for {name}: "))
    cols = int(input(f"Enter number of columns for {name}: "))
    print(f"Enter elements of {name} row-wise:")

    matrix = []
    for i in range(rows):
        row = list(map(float, input(f"Row {i+1}: ").split()))
        matrix.append(row)

    return np.array(matrix)

def show_menu():
    print("\n--- Matrix Operations Menu ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Transpose")
    print("5. Determinant")
    print("6. Exit")

# Input matrices
A = input_matrix("Matrix A")
B = input_matrix("Matrix B")

while True:
    show_menu()
    choice = input("Enter your choice (1-6): ")

    try:
        if choice == '1':
            print("\nResult (A + B):")
            print(A + B)

        elif choice == '2':
            print("\nResult (A - B):")
            print(A - B)

        elif choice == '3':
            print("\nResult (A x B):")
            print(np.dot(A, B))

        elif choice == '4':
            print("\nTranspose of Matrix A:")
            print(A.T)
            print("\nTranspose of Matrix B:")
            print(B.T)

        elif choice == '5':
            if A.shape[0] == A.shape[1]:
                print("\nDeterminant of Matrix A:")
                print(np.linalg.det(A))
            else:
                print("\nDeterminant not possible (Matrix A not square)")

        elif choice == '6':
            print("\nThank you for using Matrix Operations Tool!")
            break

        else:
            print("\nInvalid choice! Please select 1–6.")

    except Exception as e:
        print("\nError:", e)
