"""Q1. (Basic Array Creation) 
Write a program to: 
a) Create a 1D array with elements [10, 20, 30, 40, 50] using np.array(). 
b) Create a 2D array (3x3) using np.array(). 
Print both arrays along with their shape and data type (dtype). 
"""

print("Q1. (Basic Array Creation)")

import numpy as np

def main():
    print("Creating an one dimentional array:")
    
    ar = np.array([10, 20, 30, 40, 50])
    print(f"Our array is:{ar}")
    print(f"Type:{type(ar)}")
    print(f"Shape:{np.shape(ar)}")
    print("-"*30)
    print("Creating an 2D array of 3x3")
    ar2 = np.array([[ 30, 40, 50],[10, 20, 30],[10, 20, 50]])
    print(f"Our array is:{ar2}")
    print(f"Type:{type(ar2)}")
    print(f"Shape:{np.shape(ar2)}")
    
if __name__ == "__main__":
    main()
