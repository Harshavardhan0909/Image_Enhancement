from training.train import train
from evaluation.test import test
from config import config

if __name__ == "__main__":
    train(config)
    test(config)
