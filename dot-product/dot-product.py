import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    # Write code here
    x = np.array(x)
    y = np.array(y)
    
    ans = x@y.T
    # dr = np.linalg.norm(x) * np.linalg.norm(y)

    return ans