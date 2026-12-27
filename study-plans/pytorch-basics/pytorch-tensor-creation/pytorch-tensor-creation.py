import torch

def create_tensor(method: str, shape: list, value: float = 0.0) -> torch.Tensor:
    """
    Returns a float32 tensor with the requested shape.
    """
    tensors = None
    if method=="zeros":
        tensors= torch.zeros(shape)
    elif method=="ones":
        tensors=torch.ones(shape)
    else:
        tensors=torch.zeros(shape)+value
    return tensors.to(torch.float32)