from math import ceil
import matplotlib.pyplot as plt 
import seaborn as sns 

sns.set_theme(style="whitegrid")

def plot_images(images, titles, columns): 
    rows = ceil(len(images)/columns)
    fig, axes = plt.subplots(rows, columns, figsize=(2.4*columns, 1.9*rows), squeeze=False)
    for ax in axes.flat:
        ax.axis("off")
    for ax, image, title in zip(axes.flat, images, titles):
        ax.imshow(image)
        ax.set_title(title)
    
    fig.tight_layout()
    
def plot_channel_histograms(X):
    fig, axes = plt.subplots(1, 3, figsize=(10, 2.8), sharex=True, sharey=True)
    for channel, name in enumerate(["red", "green", "blue"]):
        ax, values = axes[channel], X[..., channel].ravel()
        ax.hist(values, bins=64, range=(0, 1), density=True, histtype="stepfilled", color=f"tab:{name}")
        ax.set(title=f"{name}: mean {values.mean():.2f}, std {values.std():.2f}", xlabel="Pixel value")
    axes[0].set_ylabel("Density")
    fig.tight_layout()