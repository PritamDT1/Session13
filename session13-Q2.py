"""Q2. (np.zeros() and np.ones()) 
Create the following using NumPy: 
a) A 1D array of 8 zeros. 
b) A 2D array of shape (4, 4) filled with ones. 
c) A 3x3 matrix of zeros. 
Print all arrays with proper labels. 
"""

print("Q2. (np.zeros() and np.ones())")

import numpy as np

def main():
    print("Creating an one dimentional array of 8 Zeros:")
    
    ar = np.zeros(8)
    print(f"Our array is:{ar}")
    print(f"Type:{type(ar)}")
    print(f"Shape:{np.shape(ar)}")
    print("-"*30)
    print("Creating an 2D array of shape(4,4) filled with ones:")
    ar2 = np.ones((4,4))
    print(f"Our array is:{ar2}")
    print(f"Type:{type(ar2)}")
    print(f"Shape:{np.shape(ar2)}")
    print("-"*30)
    print("Creating a 3x3 matrix of zeros:")
    ar3 = np.zeros((3,3))
    print(f"Our array is:{ar3}")
    print(f"Type:{type(ar3)}")
    print(f"Shape:{np.shape(ar3)}")
    
if __name__ == "__main__":
    main()
