# Breast Cancer Classification with Grad-CAM

**Status: notebook uploaded; real-data execution pending.**

[Open the notebook in Google Colab](https://colab.research.google.com/github/NapoleonBonaprt/Breast_Cancer/blob/main/Breast_Cancer.ipynb)

1. Select Runtime > Change runtime type > T4 GPU.
2. Select Runtime > Run all. The notebook downloads and verifies the existing dataset.zip from Git LFS.
3. After the final cell, save results.zip (metrics, figures, model and audit files).

The project includes image cleaning, exact duplicate removal, training/validation/test partitions, CNN training, classification metrics, Grad-CAM, and faithfulness, stability and explanation coverage evaluation. The report is maintained separately. No measured results are claimed before execution.

The experiment is educational, not a clinically validated diagnostic system. Exact duplicate removal cannot guarantee patient-level independence.
