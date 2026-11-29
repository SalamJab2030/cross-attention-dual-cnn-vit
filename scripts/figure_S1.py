# =====================================================================
# SUPPLEMENTARY FIGURE S1 - representative images (standalone cell)
# BreastMNIST, BloodMNIST (MedMNIST+ 224, Zenodo 10519652), DermaMNIST-E (Zenodo 12739457):
#   the first test image of each class (by index), shown in the class order used in the paper.
# BUS-BRA (Zenodo 7730709): the first malignant and the first benign image (by image ID),
#   loaded exactly as in the external test (RGB, 224 x 224).
# Files are downloaded directly; a file already on the local disk of this session is reused.
# Output: FigureS1.png (300 dpi) and FigureS1.pdf in paper_tables_figures/proposed_with_dermamnist_e
# =====================================================================
import os, glob, hashlib, zipfile, urllib.request
import numpy as np, pandas as pd, matplotlib.pyplot as plt
from tqdm.auto import tqdm
from tensorflow.keras.utils import load_img

if not os.path.isdir("/content/drive/MyDrive"):
    from google.colab import drive
    drive.mount("/content/drive")
OUT_DIR = "/content/drive/MyDrive/CrossAttn/results/paper_tables_figures/proposed_with_dermamnist_e"
TMP = "/content/CrossAttn/data/figureS1"
os.makedirs(OUT_DIR, exist_ok=True); os.makedirs(TMP, exist_ok=True)

FILES = {
    "breastmnist":  ("https://zenodo.org/records/10519652/files/breastmnist_224.npz?download=1", "breastmnist_224.npz", "b56378a6eefa9fed602bb16d192d4c8b"),
    "bloodmnist":   ("https://zenodo.org/records/10519652/files/bloodmnist_224.npz?download=1", "bloodmnist_224.npz", "b718ff6835fcbdb22ba9eacccd7b2601"),
    "dermamnist_e": ("https://zenodo.org/records/12739457/files/dermamnist_extended_224.npz?download=1", "dermamnist_extended_224.npz", "b59d6a78a036a0bb48a1eff13d94333c"),
    "busbra":       ("https://zenodo.org/records/7730709/files/BUSBRA.zip?download=1", "BUSBRA.zip", "94395b21049c12fd8973554ac93f1977"),
}

def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

def get(key):
    url, name, ref = FILES[key]
    # reuse a copy already on the local disk of this session (raw folders of the training notebooks)
    local = glob.glob(f"/content/CrossAttn/data/*/raw/{name}") + glob.glob(f"/content/{name}") + glob.glob(os.path.join(TMP, name))
    for p in local:
        if md5(p) == ref:
            print(f"{name}: local copy verified ({p})"); return p
    dst = os.path.join(TMP, name)
    with urllib.request.urlopen(url) as r, open(dst, "wb") as f, \
         tqdm(total=int(r.headers.get("Content-Length", 0)), unit="B", unit_scale=True, desc=name) as bar:
        for b in iter(lambda: r.read(1 << 20), b""):
            f.write(b); bar.update(len(b))
    assert md5(dst) == ref, f"MD5 mismatch for {name}"
    print(f"{name}: downloaded and verified"); return dst

# label index -> name, in the order used in the paper
ROWS = [
    ("BreastMNIST",  "breastmnist",  [(0, "Malignant"), (1, "Normal/benign")]),
    ("BloodMNIST",   "bloodmnist",   [(0, "BAS"), (1, "EOS"), (2, "EBL"), (3, "IG"), (4, "LYM"), (5, "MON"), (6, "NEU"), (7, "PLT")]),
    ("DermaMNIST-E", "dermamnist_e", [(0, "AK"), (1, "BCC"), (2, "BKL"), (3, "DF"), (5, "NV"), (4, "MEL"), (6, "VASC")]),
]

panels = []   # (row title, [(image, label), ...])
for title, key, classes in ROWS:
    z = np.load(get(key))
    X, y = z["test_images"], z["test_labels"].ravel()
    # check the label mapping against the known test-set counts
    assert {"breastmnist": (0, 42), "bloodmnist": (7, 470), "dermamnist_e": (5, 908)}[key][1] == \
           (y == {"breastmnist": 0, "bloodmnist": 7, "dermamnist_e": 5}[key]).sum(), f"unexpected labels in {key}"
    panels.append((title, [(X[np.flatnonzero(y == k)[0]], name) for k, name in classes]))
    del X, z

# BUS-BRA
bdir = os.path.join(TMP, "busbra")
if not glob.glob(os.path.join(bdir, "**", "bus_data.csv"), recursive=True):
    with zipfile.ZipFile(get("busbra")) as zf:
        zf.extractall(bdir)
meta = pd.read_csv(glob.glob(os.path.join(bdir, "**", "bus_data.csv"), recursive=True)[0]).sort_values("ID")
imgs = {os.path.splitext(os.path.basename(p))[0]: p
        for p in glob.glob(os.path.join(bdir, "**", "*.png"), recursive=True) if "mask" not in p.lower()}
bus = []
for patho, name in [("malignant", "Malignant"), ("benign", "Benign")]:
    iid = meta.loc[meta["Pathology"].str.lower().str.strip() == patho, "ID"].iloc[0]
    bus.append((np.array(load_img(imgs[iid], target_size=(224, 224), color_mode="rgb")), name))
panels.append(("BUS-BRA (external)", bus))

# figure: one row per dataset
ncol = max(len(p) for _, p in panels)
fig, axes = plt.subplots(len(panels), ncol, figsize=(1.9 * ncol, 2.2 * len(panels)))
for r, ((title, items), letter) in enumerate(zip(panels, "abcd")):
    for c in range(ncol):
        ax = axes[r, c]; ax.axis("off")
        if c < len(items):
            im, lab = items[c]
            ax.imshow(im.squeeze(), cmap="gray" if im.ndim == 2 or im.shape[-1] == 1 else None)
            ax.set_title(lab, fontsize=9)
    axes[r, 0].text(-0.08, 1.18, f"({letter}) {title}", transform=axes[r, 0].transAxes,
                    fontsize=10, fontweight="bold", ha="left", va="bottom")
fig.tight_layout(h_pad=1.6)
fig.savefig(os.path.join(OUT_DIR, "FigureS1.png"), dpi=300, bbox_inches="tight")
fig.savefig(os.path.join(OUT_DIR, "FigureS1.pdf"), bbox_inches="tight")
plt.show(); plt.close(fig)
print("Saved:", os.path.join(OUT_DIR, "FigureS1.png"), "and .pdf")
