import torch

def bce_with_logits(logits, targets):
    return round((torch.clamp(logits,min=0) - logits*targets + torch.log(1+torch.exp(-torch.abs(logits)))).mean().item(),4)
