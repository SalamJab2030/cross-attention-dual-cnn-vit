# Cross-Attention Transformers with Heterogeneous Dual Feature Extraction Networks

Code and results for the article *Cross-Attention Transformers with Heterogeneous Dual Feature Extraction Networks for Biomedical Image Classification* (S. J. Edan, M.-R. Feizi-Derakhshi, M. Asadpour; *Scientific Reports*).

EfficientNet-B0 and Xception feature maps are projected to 256 channels, split into 49 patch tokens plus a CLS token per stream, and fused by six transformer blocks with bidirectional token-level cross-attention.

## Executed notebooks

The three notebooks are kept **with all their outputs, exactly as executed** for the article. They can be viewed without running them:

| Notebook | Open in Colab (outputs shown) | nbviewer | HTML copy |
|---|---|---|---|
| BreastMNIST + external test on BUS-BRA | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SalamJab2030/cross-attention-dual-cnn-vit/blob/main/notebooks/CrossAttn_BreastMNIST_BUS-BRA.ipynb) | [view](https://nbviewer.org/github/SalamJab2030/cross-attention-dual-cnn-vit/blob/main/notebooks/CrossAttn_BreastMNIST_BUS-BRA.ipynb) | [`html/CrossAttn_BreastMNIST_BUS-BRA.html`](notebooks/html/CrossAttn_BreastMNIST_BUS-BRA.html) |
| BloodMNIST | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SalamJab2030/cross-attention-dual-cnn-vit/blob/main/notebooks/CrossAttn_BloodMNIST.ipynb) | [view](https://nbviewer.org/github/SalamJab2030/cross-attention-dual-cnn-vit/blob/main/notebooks/CrossAttn_BloodMNIST.ipynb) | [`html/CrossAttn_BloodMNIST.html`](notebooks/html/CrossAttn_BloodMNIST.html) |
| DermaMNIST-E | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SalamJab2030/cross-attention-dual-cnn-vit/blob/main/notebooks/CrossAttn_DermaMNIST-E.ipynb) | [view](https://nbviewer.org/github/SalamJab2030/cross-attention-dual-cnn-vit/blob/main/notebooks/CrossAttn_DermaMNIST-E.ipynb) | [`html/CrossAttn_DermaMNIST-E.html`](notebooks/html/CrossAttn_DermaMNIST-E.html) |

The BloodMNIST and DermaMNIST-E notebooks (about 12 MB each) may be too large for the GitHub preview; please use one of the links above. The HTML copies can be downloaded and opened in any browser.

## Where each result of the article is

All tables and figures are produced by the notebooks and saved as CSV/PNG files. The files are included in `results/` (same folder structure as written by the notebooks); `<dataset>` is `breastmnist`, `bloodmnist` or `dermamnist_e`. File names inside `paper_tables_figures/` follow the numbering used in the notebooks, not the final numbering of the article.

| Article | Notebook, cell | File in `results/` |
|---|---|---|
| Table 2 (datasets) | DermaMNIST-E, CELL 6 | `paper_tables_figures/proposed_with_dermamnist_e/Table1.csv` |
| Table 3 (settings) | DermaMNIST-E, CELLS 6 and 8 | `paper_tables_figures/proposed_with_dermamnist_e/TableS1.csv`, `dermamnist_e/comparison/table_single_a_settings.csv` |
| Table 4 (performance) | each notebook, CELL 6 | `paper_tables_figures/proposed_with_dermamnist_e/Table2.csv`, `<dataset>/proposed/analysis/tables/table_overall.csv` |
| Table 5 (ablation) | each notebook, CELL 8 | `<dataset>/comparison/table_ablation_performance_cost.csv` |
| Table 6 (baselines) | each notebook, CELL 8 | `<dataset>/comparison/table_baselines_performance_cost.csv`; published results: `paper_tables_figures/proposed_with_dermamnist_e/Table4.csv` |
| Table 7 (computational cost) | DermaMNIST-E, CELL 8 | `dermamnist_e/comparison/table_single_b_cost.csv` |
| Fig. 2 (confusion matrices, ROC and PR curves) | DermaMNIST-E, CELL 6 | `paper_tables_figures/proposed_with_dermamnist_e/Figure2.png` |
| Fig. 3 (Grad-CAM examples) | each notebook, CELL 10 | `<dataset>/proposed/interpretability/figure3_gradcam_examples.png` (selected rows) |
| Fig. 4 (t-SNE) | each notebook, CELL 10 | `<dataset>/proposed/interpretability/figure4_tsne.png` |
| Supplementary Tables S1–S3 (per-class performance) | each notebook, CELL 6 | `<dataset>/proposed/analysis/tables/table_per_class.csv` |
| Supplementary Table S4 (operating points, calibration) | each notebook, CELL 6 | `<dataset>/proposed/analysis/tables/table_operating_points.csv`, `table_calibration.csv` |
| Supplementary Table S5 (BUS-BRA) | BreastMNIST, CELL 9 | `external_busbra/proposed/table_external_overall.csv`, `table_external_operating_points.csv` |
| Supplementary Table S6 (attribution) | each notebook, CELL 10 | `<dataset>/proposed/interpretability/table_randomisation_test.csv`, `table_deletion_insertion.csv`, `table_gradcam_agreement.csv`, `table_lambda_analysis.csv`; `breastmnist/proposed/interpretability/table_localisation_busbra.csv` |
| Supplementary Table S7 (separability) | each notebook, CELL 10 | `<dataset>/proposed/interpretability/table_embedding_separability.csv` |
| Supplementary Table S8 (paired statistics) | each notebook, CELL 8 | `<dataset>/comparison/table_ablation_paired_image_level.csv`, `table_ablation_paired_seed_level.csv`, `table_baselines_paired_image_level.csv`, `table_baselines_paired_seed_level.csv` |
| Supplementary Table S9 (per-class recall) | each notebook, CELL 8 | `<dataset>/comparison/table_ablation_per_class_recall.csv`, `table_baselines_per_class_recall.csv` |
| Supplementary Fig. S1 (example images) | `scripts/figure_S1.py` | `paper_tables_figures/proposed_with_dermamnist_e/FigureS1.png` |
| Supplementary Fig. S2 (decision curves) | each notebook, CELL 6 | `<dataset>/proposed/analysis/figures/decision_curve.png` |
| Supplementary Fig. S3 (BUS-BRA) | BreastMNIST, CELL 9 | `external_busbra/proposed/figure_external_busbra.png` |
| Supplementary Fig. S4 (cross-attention weights) | each notebook, CELL 10 | `<dataset>/proposed/interpretability/figure_cross_attention_maps.png` |
| Supplementary Fig. S5 (Grad-CAM, all classes) | each notebook, CELL 10 | `<dataset>/proposed/interpretability/figure3_gradcam_examples.png` |
| Supplementary Fig. S6 (training curves) | each notebook, CELL 8 | `<dataset>/comparison/training_curves_all_models.png` |

The per-seed predictions (`test_predictions.npz`, `val_predictions.npz`), training histories, metrics and configuration files of every model, and the trained weights of the proposed model, are in the Zenodo record below.

## Notebook cells

| Cell | Purpose |
|---|---|
| 0 | Settings (dataset, seeds 0–4, 50 epochs, learning rate 1e-4, batch size 32, 224 × 224) |
| 1 – 2 | Download the official splits and build the arrays |
| 3 – 4 | Seed function, model and training function |
| 5 | Train the proposed model (five seeds) |
| 6 | Analysis of the proposed model: metrics with bootstrap CIs, calibration, operating points, decision curves |
| 7 | Train the ablation variants and the re-trained baselines with the same protocol |
| 8 | Comparison with all variants: performance, cost, paired statistics, training curves |
| 9 | External test on BUS-BRA (BreastMNIST notebook only; no training) |
| 10 | Grad-CAM, randomisation, deletion/insertion, cross-attention maps and embeddings (no training) |

Run the cells in order. Finished seeds are skipped when a cell is re-run. In the DermaMNIST-E notebook the cells appear in the order 0–5, 7, 6, 8, 10.

Two remarks on the printed outputs: where CELL 6 was run before CELL 7, the rows of the re-trained baselines in its comparison table are shown as "(pending)"; their values are given by CELL 8. Reference numbers printed in the table notes (e.g. [26]) follow an earlier draft of the article and not its final numbering.

## Running

1. Open a notebook in Google Colab with a GPU.
2. Run CELL 0. Google Drive is mounted and results are written to `MyDrive/CrossAttn/results/<dataset>/<model>/seed<k>/`.
3. The datasets are downloaded automatically from their official sources (see Data). For CELL 9, download `BUSBRA.zip` from the official record (<https://doi.org/10.5281/zenodo.7730709>) and place it at `/content/BUSBRA.zip`.

## Data

The datasets are not redistributed here; they are obtained from their official sources:

- BreastMNIST and BloodMNIST, 224 × 224 MedMNIST+ release (downloaded by the `medmnist` package): <https://doi.org/10.5281/zenodo.10519652>
- DermaMNIST-E (downloaded in CELL 1, MD5-checked): <https://doi.org/10.5281/zenodo.12739457>
- BUS-BRA: <https://doi.org/10.5281/zenodo.7730709>

## Predictions, logs and trained weights

<https://doi.org/10.5281/zenodo.24663469> (licence CC BY 4.0):

- `results_<dataset>.zip`, `results_external_busbra.zip`, `results_paper_tables_figures.zip`: all models and seeds — predictions, training histories, metrics, configurations, analysis tables and figures, Grad-CAM arrays (no weights);
- `weights_<dataset>_proposed.zip`: `best_model.pt` of the proposed model for seeds 0–4, with its configuration files;
- `MD5SUMS.txt`.

## Environment

Python 3.13.16, PyTorch 2.14.1 (CUDA 13.0), torchvision 0.29.1, timm 1.0.31 (`requirements.txt`).
GPUs: NVIDIA L4 (BreastMNIST) and NVIDIA A100 (BloodMNIST, DermaMNIST-E). Results may differ slightly on other hardware or library versions.

## Licence and citation

Code: MIT licence (`LICENSE`). Results and trained weights (Zenodo record above): CC BY 4.0. If you use this code, please cite the article (`CITATION.cff`).
