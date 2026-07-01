"""Q5. (Random Arrays) 
Write a program to generate: 
a) A 1D array of 10 random numbers between 0 and 1 using np.random.rand(). 
b) A 3x3 matrix of random numbers from standard normal distribution using np.random.randn(). 

c) A 2D array (4x5) of random integers between 10 and 50 using np.random.randint(). 
Print all with proper headings. 
"""

print("Q5. (Random Arrays) ")

import numpy as np

def main():
    print("a) A 1D array of 10 random numbers between 0 and 1 using np.random.rand().")
    
    ar = np.random.rand(10)
    print(f"Our array is:{ar}")
    print(f"Type:{type(ar)}")
    print(f"Shape:{np.shape(ar)}")
    print("-"*30)
    print("b) A 3x3 matrix of random numbers from standard normal distribution using np.random.randn(). ")
    ar2 = np.random.randn(3,3)
    print(f"Our array is:{ar2}")
    print(f"Type:{type(ar2)}")
    print(f"Shape:{np.shape(ar2)}")
    print("-"*30)
    print("c) A 2D array (4x5) of random integers between 10 and 50 using np.random.randint().")
    ar3 = np.random.randint(10,50,(4,5))
    print(f"Our array is:{ar3}")
    print(f"Type:{type(ar3)}")
    print(f"Shape:{np.shape(ar3)}")
    
if __name__ == "__main__":
    main()