import kagglehub
import numpy as np
import pandas as pd
from PIL import Image 
from sklearn.model_selection import StratifiedKFold
from src.config import CLASSES, DATA_DIR, IMAGE_SIZE, SEED, SPLIT_FILE

def download_dataset():
    kagglehub.dataset_download("drgfreeman/rockpaperscissors/versions/2", output_dir=str(DATA_DIR))

def list_images():
    rows = [] 
    for label in CLASSES:
        names = sorted(path.name for path in (DATA_DIR/label).glob("*.png"))
        rows += [(f"{label}/{name}", label) for name in names]
    return pd.DataFrame(rows, columns=["path", "label"])

def split_train_test(images):
    folds = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
    _, test_index = next(folds.split(images, images["label"]))
    
    split = images.assign(subset="train")
    split.loc[test_index, "subset"] = "test"
    SPLIT_FILE.parent.mkdir(exist_ok=True)
    split.to_csv(SPLIT_FILE, index=False)
    return split

def preprocess(image):
    height, width = IMAGE_SIZE
    resized = image.convert("RGB").resize((width, height), Image.Resampling.BILINEAR)
    return np.asarray(resized, dtype=np.float32) / 255

def load_subset(name):
    split = pd.read_csv(SPLIT_FILE)
    subset = split[split["subset"] == name]
    X = np.stack([preprocess(Image.open(DATA_DIR / path)) for path in subset["path"]])
    y = subset["label"].map(CLASSES.index).to_numpy()
    return X,y 