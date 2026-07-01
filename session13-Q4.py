"""Q4. (np.linspace()) 
Use np.linspace() to create: 
a) 10 equally spaced numbers between 0 and 5. 
b) 15 equally spaced numbers between -10 and 10. 
Print the arrays and their length. 
"""

print("Q4. (np.linspace())")

import numpy as np

def main():
    print("a) 10 equally spaced numbers between 0 and 5. ")
    
    ar = np.linspace(0,5,10)
    print(f"Our array is:{ar}")
    print(f"Type:{type(ar)}")
    print(f"Shape:{np.shape(ar)}")
    print("-"*30)
    print("b) 15 equally spaced numbers between -10 and 10.")
    ar2 = np.linspace(-10,10,15)
    print(f"Our array is:{ar2}")
    print(f"Type:{type(ar2)}")
    print(f"Shape:{np.shape(ar2)}")
    
if __name__ == "__main__":
    main()
