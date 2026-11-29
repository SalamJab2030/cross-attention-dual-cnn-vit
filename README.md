# Cross-Attention Transformers with Heterogeneous Dual Feature Extraction Networks

Code and results for the article *Cross-Attention Transformers with Heterogeneous Dual Feature Extraction Networks for Biomedical Image Classification* (S. J. Edan, M.-R. Feizi-Derakhshi, M. Asadpour; *Scientific Reports*).

EfficientNet-B0 and Xception feature maps are projected to 256 channels, split into 49 patch tokens plus a CLS token per stream, and fused by six transformer blocks with bidirectional token-level cross-attention.

## Executed notebooks

The three notebooks are kept **with all their outputs, exactly as executed** for the article. They can be viewed without running them:

| Notebook | Open in Colab (outputs shown) | nbviewer |
|---|---|---|
| BreastMNIST + external test on BUS-BRA | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SalamJab2030/cross-attention-dual-cnn-vit/blob/main/notebooks/CrossAttn_BreastMNIST_BUS-BRA.ipynb) | [view](https://nbviewer.org/github/SalamJab2030/cross-attention-dual-cnn-vit/blob/main/notebooks/CrossAttn_BreastMNIST_BUS-BRA.ipynb) |
| BloodMNIST | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SalamJab2030/cross-attention-dual-cnn-vit/blob/main/notebooks/CrossAttn_BloodMNIST.ipynb) | [view](https://nbviewer.org/github/SalamJab2030/cross-attention-dual-cnn-vit/blob/main/notebooks/CrossAttn_BloodMNIST.ipynb) |
| DermaMNIST-E | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SalamJab2030/cross-attention-dual-cnn-vit/blob/main/notebooks/CrossAttn_DermaMNIST-E.ipynb) | [view](https://nbviewer.org/github/SalamJab2030/cross-attention-dual-cnn-vit/blob/main/notebooks/CrossAttn_DermaMNIST-E.ipynb) |

The BloodMNIST and DermaMNIST-E notebooks (about 12 MB each) may be too large for the GitHub preview; please use one of the links above.

## Where each result of the article is

All tables and figures are produced by the notebooks and saved as CSV/PNG files. The files are included in `results/` (same folder structure as written by the notebooks); `<dataset>` is `breastmnist`, `bloodmnist` or `dermamnist_e`. File names inside `paper_tables_figures/` follow the numbering used in the notebooks, not the final numbering of the article.

| Article | Notebook, cell | File in `results/` |
|---|---|---|
| Table 2 (datasets) | DermaMNIST-E, CELL 6 | `paper_tables_figures/proposed_with_dermamnist_e/Table1.csv` |
| Table 3 (settings) | DermaMNIST-E, CELLS 6 and 8 | `paper_tables_figures/proposed_with_dermam
