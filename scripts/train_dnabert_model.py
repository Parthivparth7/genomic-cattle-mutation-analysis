"""
DNABERT Training Pipeline
-------------------------

Trains the mutation detection model
to classify genomic sequences between:

0 -> Bos indicus
1 -> Bos taurus
"""

import torch
import torch.nn as nn
from torch.utils.data import DataLoader

from models.dnabert_mutation_model import DNABERTMutationModel
from scripts.genomic_dataset_loader import GenomicDataset


# -------------------------------------------------
# Training parameters
# -------------------------------------------------

BATCH_SIZE = 8
EPOCHS = 5
LEARNING_RATE = 0.001


# -------------------------------------------------
# Load datasets
# -------------------------------------------------

indicus_dataset = GenomicDataset(
    fastq_dir="data/raw_fastq/indicus",
    label=0
)

taurus_dataset = GenomicDataset(
    fastq_dir="data/raw_fastq/taurus",
    label=1
)

dataset = indicus_dataset + taurus_dataset


train_loader = DataLoader(
    dataset,
    batch_size=BATCH_SIZE,
    shuffle=True
)


# -------------------------------------------------
# Model
# -------------------------------------------------

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

model = DNABERTMutationModel()

model = model.to(device)

criterion = nn.CrossEntropyLoss()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=LEARNING_RATE
)


# -------------------------------------------------
# Training loop
# -------------------------------------------------

for epoch in range(EPOCHS):

    total_loss = 0

    for tokens, labels in train_loader:

        tokens = tokens.to(device)

        labels = labels.to(device)

        optimizer.zero_grad()

        logits, probs = model(tokens)

        loss = criterion(logits, labels)

        loss.backward()

        optimizer.step()

        total_loss += loss.item()

    print(f"Epoch {epoch+1}/{EPOCHS} Loss: {total_loss:.4f}")


# -------------------------------------------------
# Save model
# -------------------------------------------------

torch.save(
    model.state_dict(),
    "models/dnabert_mutation_model.pt"
)

print("Model saved to models/dnabert_mutation_model.pt")