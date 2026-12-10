import torch
import torch.nn as nn


def single_neuron_forward(x):
    W = torch.tensor([[0.5, -0.2, 0.3]])
    b = torch.tensor([0.1])
    return (x @ W.T + b).item()
