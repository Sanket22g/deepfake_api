import torch
import torch.nn as nn
from efficientnet_pytorch import EfficientNet


class MyModel(nn.Module):
    def __init__(self, num_classes=2):
        super(MyModel, self).__init__()
        # Create EfficientNet-B0 and directly assign it (not wrapped)
        # This matches the checkpoint structure exactly
        base_model = EfficientNet.from_name('efficientnet-b0', num_classes=num_classes)
        # Copy all attributes from base_model to self
        for name, module in base_model.named_children():
            setattr(self, name, module)
        self._conv_stem = base_model._conv_stem
        self._bn0 = base_model._bn0
        self._blocks = base_model._blocks
        self._conv_head = base_model._conv_head
        self._bn1 = base_model._bn1
        self._avg_pooling = base_model._avg_pooling
        self._dropout = base_model._dropout
        self._fc = base_model._fc
        self._swish = base_model._swish
    
    def forward(self, x):
        # Use EfficientNet forward logic
        x = self._swish(self._bn0(self._conv_stem(x)))
        for idx, block in enumerate(self._blocks):
            x = block(x)
        x = self._swish(self._bn1(self._conv_head(x)))
        x = self._avg_pooling(x)
        x = x.flatten(start_dim=1)
        x = self._dropout(x)
        x = self._fc(x)
        return x
