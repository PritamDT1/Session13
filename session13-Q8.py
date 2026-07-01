"""Q8. (Properties of Arrays) 
Create a 4x4 matrix of random integers between 1 and 100. 
Print: 
Shape 
Dimension (ndim) 
Total number of elements (size) 
Data type 
Minimum and maximum values 
"""

print("Q8. (Properties of Arrays)")

import numpy as np

def main():
    print("Creating a 4x4 matrix of random integers between 1 and 100")
    
    mat = np.random.randint(1,100,(4,4))
    print(F"Matrix:{mat}")
    print("-"*30)
    print(f"Shape:{np.shape(mat)}")
    print(f"Dimension:{np.ndim(mat)}")
    print(f"Total no Elements:{np.size(mat)}")
    print(f"Data type:{type(mat)}")
    mat.sort()
    largest = []
    smallest = []
    for i in range(4):
        smallest.append(mat[i][0])
        largest.append(mat[i][-1])
    smallest.sort()
    largest.sort()   
    print(f"Minimum Value:{smallest[0]}")
    print(f"Maximum Value:{largest[-1]}")
   
if __name__ == "__main__":
    main()