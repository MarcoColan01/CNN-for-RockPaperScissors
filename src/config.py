from pathlib import Path 

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
SPLIT_FILE = ROOT / "splits" / "train_test.csv"

SEED = 42 
CLASSES = ["rock", "paper", "scissors"]
IMAGE_SIZE = (128,192)