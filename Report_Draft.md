# Breast Cancer Classification with Grad-CAM

**Methodology draft — real-data results not yet available.**

## 1. Objective
The project investigates binary classification of breast ultrasound images into benign and malignant categories with a convolutional neural network (CNN). Grad-CAM is used to visualize image regions that contribute to predictions; explanations are evaluated quantitatively.

## 2. Dataset and preprocessing
The uploaded archive is recorded in Git LFS with a declared size of 591,742,845 bytes. The archive has not yet been accessed in the execution environment. The notebook verifies the SHA-256 checksum, excludes masks and unreadable or unlabelled images, and removes duplicates based on resized grayscale pixel hashes. Conflicting-label duplicates are excluded. Images are resized to 128 × 128 and normalized to [0,1]. Existing partitions are preserved when present; missing partitions are stratified from training data. Patient-level independence cannot be verified without patient identifiers.

## 3. CNN architecture and training
Four convolutional layers, ReLU activations, three max-pooling layers, global average pooling, a dense layer of 32 units, dropout of 0.3, and two output logits are used. Training uses Adam, sparse categorical cross-entropy, balanced class weights, 32-image batches, and up to 25 epochs with validation-loss early stopping.

## 4. Explainability
Grad-CAM combines the last convolutional feature maps using spatially averaged gradients of the predicted class logit. The weighted sum is rectified, resized and normalized. Original images, heatmaps and overlays are exported.

Faithfulness compares the confidence drop after masking the most salient 20% of pixels against five random masks of equal size. Stability is measured by cosine similarity under three small Gaussian-noise trials with a fixed target. Coverage is the proportion of test images with finite, nonzero maps.

## 5. Results
| Measurement | Observed result |
| --- | --- |
| Clean images and split sizes | Not measured |
| Test accuracy and ROC-AUC | Not measured |
| Per-class precision, recall and F1 | Not measured |
| Faithfulness: salient and random confidence drops | Not measured |
| Stability | Not measured |
| Coverage | Not measured |

No real-data training or testing has been completed. Results and figures will need to be populated from an actual notebook run.

## 6. Discussion and limitations
A larger confidence drop after salient-region masking would support faithfulness under the chosen protocol. High cosine similarity would support stability at the tested noise level. These measures do not establish clinical correctness. Near-duplicates, patient overlap, acquisition differences and coarse heatmap resolution are potential limitations.

## 7. Conclusion
The workflow has been implemented, but its predictive and explanation performance remains undetermined until real-data execution is completed. The project is educational, not a clinically validated diagnostic system.
