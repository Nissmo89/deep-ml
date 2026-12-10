import torch
import torch.nn as nn

def linear_forward(x: torch.Tensor, W: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
   return x @ W.T + b

def two_layer_mlp_forward(x, w1, b1, w2, b2):
    h1 = linear_forward(x, w1, b1)
    a1 = torch.relu(h1)
    out = linear_forward(a1, w2, b2)
    return out.item()
