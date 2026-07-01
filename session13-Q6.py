"""Q6. (Vectors and Basic Operations) 
Create two vectors: 
v1 = np.array([2, 4, 6, 8]) 
v2 = np.array([1, 3, 5, 7]) 
Perform and print: 
Addition 
Subtraction 
Element-wise multiplication 
Dot product 
"""

print("Q6. (Vectors and Basic Operations) ")

import numpy as np

def main():
    print("Creating Two Vectors:")
    v1 = np.array([2, 4, 6, 8]) 
    v2 = np.array([1, 3, 5, 7]) 
    print(f"First vector:{v1}")
    print(f"Second vector:{v2}")
    print("-"*30)
    print(f"Addition:{np.add(v1,v2)}")
    print(f"Substraction:{np.subtract(v1,v2)}")
    print(f"Multiplication:{np.multiply(v1,v2)}")
    print(f"Dot product:{np.dot(v1,v2)}")
    
if __name__ == "__main__":
    main()
