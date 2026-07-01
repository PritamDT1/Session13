"""Q9. (Combined - Random + Reshape + Statistics) 
Generate a 1D array of 20 random integers between 1 and 50 using 
np.random.randint(). 
Reshape it into a 4x5 matrix. 
Print the sum, mean, and standard deviation of the matrix. 
Find the maximum value in each row. 
"""

print("Q9. (Combined - Random + Reshape + Statistics)")

import numpy as np

def main():
    print("Creating a 4x4 matrix of random integers between 1 and 100")
    
    mat = np.random.randint(1,50,20)
    print(F"Array:{mat}")
    print("-"*30)
    print(f"Shape:{np.shape(mat)}")
    print("-"*30)
    mat = np.reshape(mat,(4,5))
    print(f"After reshaping array is:{mat}")
    print(f"Sum:{np.sum(mat)}")
    print(f"Mean:{np.mean(mat)}")
    print(f"Standard Deviation:{np.std(mat)}")

    mat.sort()
    
    for i in range(4):
        print("-"*30)
        print(f"For row:{i+1}")
        print(f"Smallest:{mat[i][0]}")
        print(f"Largest:{mat[i][-1]}")
        print("-"*30)
        
   
if __name__ == "__main__":
    main()