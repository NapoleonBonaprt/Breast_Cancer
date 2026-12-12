# Breast Cancer Classification with Grad-CAM

**Status: training, held-out testing, explanation evaluation and report generation completed.**

[Verified execution](https://github.com/NapoleonBonaprt/Breast_Cancer/actions/runs/48915714492) | [Open in Google Colab](https://colab.research.google.com/github/NapoleonBonaprt/Breast_Cancer/blob/main/Breast_Cancer.ipynb)

## Results

The uploaded archive was verified by SHA-256 during execution. Of 9,016 images, 236 duplicate resized grayscale arrays were removed, leaving 8,780 images (6,326 train, 872 validation, 1,582 test).

| Metric | Value |
|---|---:|
| Test accuracy | 95.64% |
| Weighted F1 | 95.64% |
| ROC-AUC | 0.9927 |
| Malignant recall | 98.09% |
| Grad-CAM coverage | 100% |
| Mean stability (cosine similarity) | 0.9906 |
| Mean confidence drop, salient masking | 0.3823 |
| Mean confidence drop, random masking | 0.2807 |
| Faithfulness gap | 0.1016 |

## Deliverables

- [Executed notebook](Breast_Cancer_Executed.ipynb)
- [Report (PDF)](Report.pdf) and [editable report (DOCX)](Report.docx)
- [Results and saved model](results/)
- [Model metrics](results/model_metrics.csv) and [XAI metrics](results/xai_summary.csv)

The earlier methodology draft is not the final report.

## Reproduce in Colab

Open the notebook using the link above, select a GPU runtime, and run all cells. The notebook downloads and verifies dataset.zip from Git LFS and exports the model, figures and CSV results separately from the report.

This experiment is educational and not a clinically validated diagnostic system. Exact duplicate removal does not establish patient-level independence; the test scores should be interpreted with that limitation.
