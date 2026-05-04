import torch
from torch.utils.data import DataLoader
from utils.dataloader import ImageDataset
from models.cnn_model import SimpleCNN
from training.loss import get_loss
from training.optimizer import get_optimizer


def train(config):
    dataset = ImageDataset(config['train_dir']+'/input', config['train_dir']+'/target')
    loader = DataLoader(dataset, batch_size=config['batch_size'], shuffle=True)

    model = SimpleCNN()
    criterion = get_loss()
    optimizer = get_optimizer(model, config['lr'])

    for epoch in range(config['epochs']):
        total_loss = 0
        for x, y, _ in loader:
            pred = model(x)
            loss = criterion(pred, y)

            optimizer.zero_grad()
            loss.backward()
            optimizer.step()

            total_loss += loss.item()

        print(f"Epoch {epoch+1}, Loss: {total_loss/len(loader):.4f}")

    torch.save(model.state_dict(), "model.pth")
