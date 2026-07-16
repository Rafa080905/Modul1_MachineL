import torch

@torch.no_grad()
def evaluate(model, loader, device):
    model.eval()  # Matikan dropout dan batchnorm saat evaluasi

    correct = 0
    total = 0

    for xb, yb in loader:
        xb = xb.to(device)
        yb = yb.to(device)

        logits = model(xb)

        _, preds = torch.max(logits, 1)

        correct += (preds == yb).sum().item()
        total += yb.size(0)

    acc = correct / total

    return acc