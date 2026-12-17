import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    dot = 0
    a_norm = 0
    b_norm = 0
    for i in range(len(a)):
        dot += (a[i]*b[i])
        a_norm += a[i]**2
        b_norm += b[i]**2
    if a_norm == 0 or b_norm == 0:
        return 0.0
    return dot/(math.sqrt(a_norm)*math.sqrt(b_norm))
    