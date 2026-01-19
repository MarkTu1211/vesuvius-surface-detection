import torch
import torch.nn as nn
import torchvision


def build_model(num_classes: int = 1, pretrained: bool = True) -> nn.Module:
    model = torchvision.models.segmentation.deeplabv3_resnet50(weights="DEFAULT" if pretrained else None)
    in_ch = model.classifier[-1].in_channels
    model.classifier[-1] = nn.Conv2d(in_ch, num_classes, kernel_size=1)
    return model
