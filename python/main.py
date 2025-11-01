import numpy as np
import torch

def print_a_text():
    """
    """
    rs=np.random.sample(size=1)[0]
    if rs<0.5:
        print(f"random sample {rs:0.2f} lower than 0.5")
    else:
        print(f"random sample {rs:0.2f} greater than 0.5")

if __name__ == '__main__':
    """
    """
    print_a_text()