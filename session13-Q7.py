"""Q7. (Matrices and Operations) 
Create two 3x3 matrices: 
A = np.array([[1,2,3],[4,5,6],[7,8,9]]) 
B = np.array([[9,8,7],[6,5,4],[3,2,1]]) 
Perform the following: 
Matrix addition 
Matrix multiplication (@ or np.dot()) 
Element-wise multiplication (*) 
Print the results clearly. 
"""

print("Q7. (Matrices and Operations)")

import numpy as np

def main():
    print("Creating Two Matrices:")
    A = np.array([[1,2,3],[4,5,6],[7,8,9]]) 
    B = np.array([[9,8,7],[6,5,4],[3,2,1]]) 
    print(f"First Matrix:{A}")
    print(f"Second Matrix:{B}")
    print("-"*30)
    print(f"Addition:{np.add(A,B)}")
    print(f"Multiplication:{np.multiply(A,B)}")
    print(f"Dot product:{np.dot(A,B)}")
    
if __name__ == "__main__":
    main()
