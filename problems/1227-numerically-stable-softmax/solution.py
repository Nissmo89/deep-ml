import torch

def softmax(t, dim):
    max_val = torch.amax(t, dim=dim, keepdim=True)
    exp_vals = torch.exp(t - max_val)
    return exp_vals / torch.sum(exp_vals, dim=dim, keepdim=True)
