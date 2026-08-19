"""
Model definition using transfer learning.
"""

import torch.nn as nn
from torchvision import models

def get_resnet50(num_classes: int, pretrained: bool = True):
    model = models.resnet50(weights="DEFAULT" if pretrained else None)
    model.fc = nn.Linear(model.fc.in_features, num_classes)
    return model
