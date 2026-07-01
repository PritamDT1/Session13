"""Q10. (Mini Project - NumPy Application) 
Create a Simple Statistics Calculator using NumPy: 
Write a program that: 
Asks the user how many numbers they want to generate. 
Generates that many random numbers between 10 and 100 using 
np.random.randint(). 
Stores them in a 1D array. 
Prints: 
The array 
Mean, Median, Standard Deviation 
Minimum and Maximum 
Reshapes into a 2D array (if possible) and prints row-wise sum. 
Use proper comments and exception handling where needed. 
"""


print("Q10. (Mini Project - NumPy Application)")

import numpy as np

def main():
   print("Creating a simple statistics calculator using NumPy")
   cnt = int(input("How many numbers do you want to generate? "))
   print(f"Generating {cnt} random numbers between 10 and 100")
   nums = np.random.randint(10, 100, cnt)
   print(f"Array: {nums}")
   print(f"Mean:{np.mean(nums)}")
   print(f"Median:{np.median(nums)}")
   print(f"Standard Deviation:{np.std(nums)}") 
   print(f"Minimum:{np.min(nums)}")
   print(f"Maximum:{np.max(nums)}")
   try:
       num = np.reshape(nums, (int(cnt/2), 2))
       print(f"Reshaped Array:\n{num}")
       print(f"Row-wise sum: {np.sum(num, axis=1)}")
   except ValueError as v:
       print(f"Cannot reshape array into 2D array: {v}")
    
if __name__ == "__main__":
    main()