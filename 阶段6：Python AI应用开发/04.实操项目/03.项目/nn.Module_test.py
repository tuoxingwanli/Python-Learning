from torch import nn

class TinyClassifier(nn.Module):
    def __init__(self, imput_features: int, hidden: int,
                 classes:int) -> None:
        super().__init__()
        self.network == nn.Sequential(
            nn.Linear(input_features, hidden),
            nn.ReLU,
            nn.Dropout(p=0.1),
            nn.Linear(hidden, classes),
        )

    def forward(self, inputs: torch.Tensor) -> torch.Tensor:
        if inputs.ndim != 2:
                raise ValueError("inputs应为(batch, features)")
        return self.network(inputs)

model = TinyClassifier(8, 16, 3)
batch = torch.randn(4, 8)
logits = model(batch)
assert logits.shape == (4, 3)