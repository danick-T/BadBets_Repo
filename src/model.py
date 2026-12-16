import torch
from torch.nn import nn

def make_model(input_size,output_size,dropout_rate):
    model_v1 = nn.Sequential(
        nn.Linear(input_size),
        nn.ReLU(),
        nn.Dropout(dropout_rate),
        nn.Linear(),
        nn.ReLU(),
        nn.Dropout(dropout_rate),
        nn.Linear(),
        nn.ReLU(),
        nn.Dropout(dropout_rate),
        nn.Linear(),
        nn.ReLU(),
        nn.Dropout(dropout_rate),
        nn.Linear(output_size)
    )
    return model_v1