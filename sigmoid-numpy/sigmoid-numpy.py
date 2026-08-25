import numpy as np
import math

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """
    # Wriite code here
    if(isinstance(x,list)):
        x=np.array(x)
        return 1/(1+np.exp(-x))
    else:
        return 1/(1+math.exp(-x))
    
    