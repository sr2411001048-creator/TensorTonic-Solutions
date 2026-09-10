import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """
    # Write code here
    x=np.array(x,dtype=float)
    if x.ndim==1 :
        return 1/(1+np.exp(-x))
    elif x.ndim==2:
        m=x.shape[0]
        n=x.shape[1]
        for i in range(m):
            for j in range(n):
                x[i][j]=1/(1+np.exp(-x[i][j]))

        return x
            
        
    elif x==0:
        return 0.5
    