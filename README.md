# Cross-Attention Transformers with Heterogeneous Dual Feature Extraction Networks

Code and results for the article *Cross-Attention Transformers with Heterogeneous Dual Feature Extraction Networks for Biomedical Image Classification* (S. J. Edan, M.-R. Feizi-Derakhshi, M. Asadpour; *Scientific Reports*).

EfficientNet-B0 and Xception feature maps are projected to 256 channels, split into 49 patch tokens plus a CLS token per stream, and fused by six transformer blocks with bidirectional token-level cross-attention.

## Executed notebooks

The three notebooks are kept **with all their outputs, exactly as executed** for the article. They can be viewed without running them:

| Notebook | Open in Colab (outputs shown) |
|---|---|
| BreastMNIST + external test on BUS-BRA | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SalamJab2030/cross-attention-dual-cnn-vit/blob/main/notebooks/CrossAttn_BreastMNIST_BUS-BRA.ipynb) |
| BloodMNIST | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SalamJab2030/cross-attention-dual-cnn-vit/blob/main/notebooks/CrossAttn_BloodMNIST.ipynb) |
| DermaMNIST-E | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SalamJab2030/cross-attention-dual-cnn-vit/blob/main/notebooks/CrossAttn_DermaMNIST-E.ipynb) |

The BloodMNIST and DermaMNIST-E notebooks (about 12 MB each) may be too large for the GitHub preview; please use the Colab links above.

The additional experiments of the second revision are in three further notebooks, described in [Second revision: additional experiments](#second-revision-additional-experiments).

## Where each result of the article is

All tables and figures are produced by the notebooks and saved as CSV/PNG files. The files are included in `results/` (same folder structure as written by the notebooks); `<dataset>` is `breastmnist`, `bloodmnist` or `dermamnist_e`. File names inside `paper_tables_figures/` follow the numbering used in the notebooks, not the final numbering of the article. "Second-revision notebook" refers to the notebooks in `notebooks/second_revision/`; their results are printed in the cell outputs.

| Article | Notebook, cell | File in `results/` |
|---|---|---|
| Table 2 (datasets) | DermaMNIST-E, CELL 6 | `paper_tables_figures/proposed_with_dermamnist_e/Table1.csv` |
| Table 3 (settings) | DermaMNIST-E, CELLS 6 and 8 | `paper_tables_figures/proposed_with_dermamnist_e/TableS1.csv`, `dermamnist_e/comparison/table_single_a_settings.csv` |
| Table 4 (performance) | each notebook, CELL 6 | `paper_tables_figures/proposed_with_dermamnist_e/Table2.csv`, `<dataset>/proposed/analysis/tables/table_overall.csv` |
| Table 5 (ablation) | each notebook, CELL 8; with the seven new variants: each second-revision notebook, CELL 8 | `<dataset>/comparison/table_ablation_performance_cost.csv` |
| Table 6 (baselines) | each notebook, CELL 8 | `<dataset>/comparison/table_baselines_performance_cost.csv`; published results: `paper_tables_figures/proposed_with_dermamnist_e/Table4.csv` |
| Table 7 (computational cost) | DermaMNIST-E, CELL 8; new variants: second-revision DermaMNIST-E notebook, CELL 13; inference time and memory of all models: same notebook, CELL 13b | `dermamnist_e/comparison/table_single_b_cost.csv` |
| Fig. 2 (confusion matrices, ROC and PR curves) | DermaMNIST-E, CELL 6 | `paper_tables_figures/proposed_with_dermamnist_e/Figure2.png` |
| Fig. 3 (t-SNE) | each notebook, CELL 10 | `<dataset>/proposed/interpretability/figure4_tsne.png` |
| Supplementary Tables S1–S3 (per-class performance) | each notebook, CELL 6 | `<dataset>/proposed/analysis/tables/table_per_class.csv` |
| Supplementary Table S4 (operating points, calibration) | each notebook, CELL 6 | `<dataset>/proposed/analysis/tables/table_calibration.csv`; operating points (BreastMNIST and DermaMNIST-E): `table_operating_points.csv` |
| Supplementary Table S5 (BUS-BRA) | BreastMNIST, CELL 9 | `external_busbra/proposed/table_external_overall.csv`, `table_external_operating_points.csv` |
| Supplementary Table S6 (attribution) | each notebook, CELL 10 | `<dataset>/proposed/interpretability/table_randomisation_test.csv`, `table_deletion_insertion.csv`, `table_gradcam_agreement.csv`, `table_lambda_analysis.csv`; `breastmnist/proposed/interpretability/table_localisation_busbra.csv` |
| Supplementary Table S7 (separability) | each notebook, CELL 10 | `<dataset>/proposed/interpretability/table_embedding_separability.csv` |
| Supplementary Table S8 (paired statistics) | each notebook, CELL 8; with the seven new variants: each second-revision notebook, CELL 8 | `<dataset>/comparison/table_ablation_paired_image_level.csv`, `table_ablation_paired_seed_level.csv`, `table_baselines_paired_image_level.csv`, `table_baselines_paired_seed_level.csv` |
| Supplementary Table S9 (per-class recall) | each notebook, CELL 8; seven new variants: each second-revision notebook, CELL 8 | `<dataset>/comparison/table_ablation_per_class_recall.csv`, `table_baselines_per_class_recall.csv` |
| Supplementary Table S10 (checkpoint selection) | second-revision DermaMNIST-E notebook, CELL 10 | – |
| Supplementary Table S11 (standard fine-tuning recipe) | second-revision BloodMNIST and DermaMNIST-E notebooks, CELLS 14 and 15a | – |
| Supplementary Table S12 (temperature scaling) | each second-revision notebook, CELL 12 | – |
| Supplementary Table S13 (BUS-BRA, all models) | second-revision BreastMNIST notebook, CELL 11 | – |
| Supplementary Note 1 (shared code path) | see [Shared code path](#shared-code-path) | – |
| Supplementary Fig. S1 (example images) | `scripts/figure_S1.py` | `paper_tables_figures/proposed_with_dermamnist_e/FigureS1.png` |
| Supplementary Fig. S2 (decision curves) | BreastMNIST and DermaMNIST-E, CELL 6 | `breastmnist/proposed/analysis/figures/decision_curve.png`, `dermamnist_e/proposed/analysis/figures/decision_curve.png` |
| Supplementary Fig. S3 (BUS-BRA) | BreastMNIST, CELL 9 | `external_busbra/proposed/figure_external_busbra.png` |
| Supplementary Fig. S4 (cross-attention weights) | each notebook, CELL 10 | `<dataset>/proposed/interpretability/figure_cross_attention_maps.png` |
| Supplementary Fig. S5 (Grad-CAM, all classes) | each notebook, CELL 10 | `<dataset>/proposed/interpretability/figure3_gradcam_examples.png` |
| Supplementary Fig. S6 (training curves of all 22 trained models) | each second-revision notebook, CELL S6 (original models: each notebook, CELL 8) | `<dataset>/comparison/training_curves_all_models.png` (original models) |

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

## Second revision: additional experiments

The additional experiments of the second revision are in `notebooks/second_revision/`, in one executed notebook per dataset:

| Notebook | Open in Colab (outputs shown) |
|---|---|
| BreastMNIST (and the external test on BUS-BRA) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SalamJab2030/cross-attention-dual-cnn-vit/blob/main/notebooks/second_revision/CrossAttn_Extra_Experiments_BreastMNIST.ipynb) |
| BloodMNIST | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SalamJab2030/cross-attention-dual-cnn-vit/blob/main/notebooks/second_revision/CrossAttn_Extra_Experiments_BloodMNIST.ipynb) |
| DermaMNIST-E | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SalamJab2030/cross-attention-dual-cnn-vit/blob/main/notebooks/second_revision/CrossAttn_Extra_Experiments_DermaMNIST_E.ipynb) |

| Cell | Content | Notebooks |
|---|---|---|
| 0 – 4 | Settings, data, seed function, dataset class, model and training function (as in the original notebooks) | all |
| 5 | Shared definitions, copied unchanged from CELL 7 of the original notebook | all |
| 6 | Definitions of the seven new variants and parameter check | all |
| 7 | Training of the seven new variants (five seeds, same loop as the original CELL 7) | all |
| 8 | Ablation table with all seventeen variants, paired statistics and per-class recall | all |
| 10 | Proposed model without checkpoint selection (final epoch; mean of epochs 46–50) | DermaMNIST-E |
| 11 | External test on BUS-BRA for all models | BreastMNIST |
| 12 | Temperature scaling for all models | all |
| 13 | Computational cost of the new variants | DermaMNIST-E |
| 13b | Inference time and peak inference memory of all models, re-measured in one session | DermaMNIST-E |
| 14 | Proposed model with a standard fine-tuning recipe | BloodMNIST, DermaMNIST-E |
| 15a | Swin-T with the same standard fine-tuning recipe | BloodMNIST, DermaMNIST-E |
| S6 | Training curves of all 22 trained models | all |

The new variants are: CrossViT-style cross-attention (CLS query only), unidirectional cross-attention in each direction, a parameter-matched self-attention-only model, a shuffled-partner control, and two homogeneous controls (two Xception or two EfficientNet-B0 streams) with matched trainable parameters.

The notebooks were run on Google Colab in several sessions, so the execution counters were cleared; the order of execution is the order of the cells. The analysis cells read the results of the original models from the folders written by the original notebooks. On DermaMNIST-E, the runs of CELLS 14 and 15a did not save the image file names, so only seed-level statistics are used for them (Supplementary Table S11).

### Shared code path

All models in Tables 5 and 6 and in Supplementary Tables S8 and S9 use the same data loader (`MedMNISTArrayDataset`), the same training and evaluation function (`train_model()`, with `model.train()` during training, so that the batch-normalisation statistics of the frozen layers are updated, and `model.eval()` for validation and test), the same checkpoint rule (highest validation accuracy) and the same metric code. They differ only in the line that creates the model:

```python
for seed in SEEDS:
    set_seed(seed)
    train_loader = DataLoader(MedMNISTArrayDataset("train"), batch_size=32, shuffle=True)
    val_loader   = DataLoader(MedMNISTArrayDataset("val"),   batch_size=32)
    test_loader  = DataLoader(MedMNISTArrayDataset("test"),  batch_size=32)
    model = DualCNNViT(num_classes=NUM_CLASSES)   # CELL 5;  CELL 7: build(name);  new variants: build_extra(name)
    metrics, preds, labels, probs = train_model(model, train_loader, val_loader,
                                                test_loader, epochs=50, lr=1e-4)
```

`build("proposed")` returns the same `DualCNNViT`. The new variants subclass the transformer block of the proposed model and change only the named component (and, for parameter matching, the MLP width).

## Running

1. Open a notebook in Google Colab with a GPU.
2. Run CELL 0. Google Drive is mounted and results are written to `MyDrive/CrossAttn/results/<dataset>/<model>/seed<k>/`.
3. The datasets are downloaded automatically from their official sources (see Data). For CELL 9 (and CELL 11 of the second-revision BreastMNIST notebook), download `BUSBRA.zip` from the official record (<https://doi.org/10.5281/zenodo.7730709>) and place it at `/content/BUSBRA.zip`.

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
GPUs: NVIDIA L4 (BreastMNIST) and NVIDIA A100 (BloodMNIST, DermaMNIST-E). The second-revision notebooks were run on NVIDIA A100. Results may differ slightly on other hardware or library versions.

## Licence and citation

Code: MIT licence (`LICENSE`). Results and trained weights (Zenodo record above): CC BY 4.0. If you use this code, please cite the article (`CITATION.cff`).
