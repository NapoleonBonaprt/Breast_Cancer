from pathlib import Path
import pandas as pd
from docx import Document
from docx.shared import Inches, Pt, RGBColor

r = Path("results")
doc = Document()
s = doc.sections[0]
s.top_margin = s.bottom_margin = Inches(.75)
s.left_margin = s.right_margin = Inches(.8)
style = doc.styles["Normal"]
style.font.name = "Calibri"
style.font.size = Pt(11)
doc.add_heading("Breast Cancer Classification with Grad-CAM", 0)
doc.add_paragraph("Mahmoud Khaled Fekry | Basel Ahmed Mamdouh")
doc.add_heading("1. Objective", 1)
doc.add_paragraph("This experiment classifies breast ultrasound images as benign or malignant with a convolutional neural network and evaluates Grad-CAM explanations on held-out images.")
def table(csv, title):
    doc.add_heading(title, 2)
    data = pd.read_csv(r / csv).fillna("Not available")
    t = doc.add_table(rows=1, cols=len(data.columns))
    t.style = "Light Shading Accent 1"
    for c, label in zip(t.rows[0].cells, data.columns):
        c.text = str(label).replace("Unnamed: 0", "Metric")
    for row in data.itertuples(index=False, name=None):
        for c,v in zip(t.add_row().cells,row):
            c.text = f"{v:.4f}" if isinstance(v,float) else str(v)
def fig(name, caption, width=5.8):
    p = r / name
    if p.exists():
        doc.add_picture(str(p), width=Inches(width))
        doc.add_paragraph(caption, style="Caption")
doc.add_heading("2. Dataset and preparation",1)
doc.add_paragraph("The archive was verified using SHA-256. Masks, unlabelled images and unreadable files were excluded. Duplicate resized grayscale arrays and conflicting labels were removed before training. Images were resized to 128 × 128; existing test partitions were retained, and missing partitions were created using stratification.")
table("cleaning.csv","Cleaning audit")
table("split_counts.csv","Class distribution by partition")
doc.add_heading("3. Model and training",1)
doc.add_paragraph("The CNN has four convolutional layers, three max-pooling layers, global average pooling, a 32-unit dense layer, dropout (0.3), and two output logits. Adam and sparse categorical cross-entropy were used with balanced class weights, a batch size of 32, and validation-loss early stopping (maximum 25 epochs).")
h = pd.read_csv(r/"training_history.csv")
doc.add_paragraph(f"Training completed {len(h)} epochs. The lowest validation loss occurred at epoch {h.val_loss.idxmin()+1}.")
fig("training_history.png","Training and validation accuracy and loss.")
doc.add_heading("4. Held-out classification results",1)
table("model_metrics.csv","Overall test metrics")
table("classification_report.csv","Classification report")
fig("confusion_matrix.png","Confusion matrix on the held-out test set.",4.2)
fig("roc_curve.png","ROC curve for malignant classification.",4.2)
doc.add_heading("5. Explainable AI and evaluation",1)
doc.add_paragraph("Grad-CAM weights the last convolutional feature maps by the average gradients of the predicted class logit, applies ReLU, and resizes the resulting heatmap. Faithfulness compares confidence drops after masking the top 20% of pixels with five equal-sized random masks. Stability is cosine similarity under three small Gaussian perturbations for the same target. Coverage is the proportion of test images with finite, nonzero explanations.")
table("xai_summary.csv","Measured explanation metrics")
x = pd.read_csv(r/"xai_summary.csv",index_col=0).iloc[:,0]
if "faithfulness_gap" in x:
    gap=float(x["faithfulness_gap"])
    doc.add_paragraph(f"The mean salient-minus-random confidence drop was {gap:.4f}. " + ("This supports faithfulness under the tested masking protocol." if gap>0 else "This does not establish superiority to the random baseline."))
if (r/"xai_by_class.csv").exists(): table("xai_by_class.csv","Explanation metrics by actual class")
fig("xai_faithfulness.png","Mean confidence drops under salient and random masking.",4.4)
fig("gradcam.png","Examples of original images, Grad-CAM maps and overlays.",3.4)
doc.add_heading("6. Limitations and conclusion",1)
m=pd.read_csv(r/"model_metrics.csv",index_col=0).iloc[:,0]
doc.add_paragraph(f"The CNN achieved test accuracy of {float(m['accuracy']):.2%} and ROC-AUC of {float(m['roc_auc']):.4f}. Grad-CAM coverage was {float(x['coverage']):.2%}. These results describe this particular image-level experiment; duplicate removal does not establish patient-level independence. Heatmaps and masking scores do not demonstrate clinical validity or causal reasoning. The model is for educational use only.")
doc.save("Report.docx")
