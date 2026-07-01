"""Q3. (np.arange()) 
Use np.arange() to create and print the following arrays: 
a) Numbers from 0 to 20 (step 1). 
b) Even numbers from 10 to 50. 
c) Numbers from 5 to 100 with step of 5. 
"""


print("Q3. (np.arange()) ")

import numpy as np

def main():
    print("a) Numbers from 0 to 20 (step 1). ")
    
    ar = np.arange(0,20)
    print(f"Our array is:{ar}")
    print(f"Type:{type(ar)}")
    print(f"Shape:{np.shape(ar)}")
    print("-"*30)
    print("b) Even numbers from 10 to 50.")
    ar2 = np.arange(10,50,2)
    print(f"Our array is:{ar2}")
    print(f"Type:{type(ar2)}")
    print(f"Shape:{np.shape(ar2)}")
    print("-"*30)
    print("c) Numbers from 5 to 100 with step of 5. ")
    ar3 = np.arange(5,100,5)
    print(f"Our array is:{ar3}")
    print(f"Type:{type(ar3)}")
    print(f"Shape:{np.shape(ar3)}")
    
if __name__ == "__main__":
    main()
