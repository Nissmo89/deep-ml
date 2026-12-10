import torch

def flatten_then_reshape(x: torch.Tensor, new_shape) -> torch.Tensor:
    return torch.flatten(x).reshape(new_shape)


def transpose_last_two(x: torch.Tensor) -> torch.Tensor:
    if len(x.shape) < 3:
        return torch.transpose(x,0,1)
    return torch.transpose(x,1,2)