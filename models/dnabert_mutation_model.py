"""
DNABERT Mutation Detection Model
--------------------------------

This model classifies genomic sequences between:

0 -> Bos indicus
1 -> Bos taurus (Holstein-Friesian)

Architecture:
DNA sequence → k-mer tokens → Embedding → Transformer Encoder → Attention Pooling → Classifier
"""

import torch
import torch.nn as nn


class DNABERTMutationModel(nn.Module):

    def __init__(
        self,
        vocab_size=4096,      # 4^6 possible 6-mers
        embed_dim=256,
        num_heads=8,
        num_layers=4,
        hidden_dim=512,
        num_classes=2,
        dropout=0.1
    ):
        super().__init__()

        # DNA k-mer embedding
        self.embedding = nn.Embedding(vocab_size, embed_dim)

        # Transformer encoder layer
        encoder_layer = nn.TransformerEncoderLayer(
            d_model=embed_dim,
            nhead=num_heads,
            dim_feedforward=hidden_dim,
            dropout=dropout,
            batch_first=True
        )

        # Transformer stack
        self.transformer = nn.TransformerEncoder(
            encoder_layer,
            num_layers=num_layers
        )

        # Global pooling layer
        self.pool = nn.AdaptiveAvgPool1d(1)

        # Classification head
        self.classifier = nn.Linear(embed_dim, num_classes)

        self.softmax = nn.Softmax(dim=1)

    def forward(self, x):

        # x shape -> (batch_size, sequence_length)

        x = self.embedding(x)

        x = self.transformer(x)

        x = x.permute(0, 2, 1)

        x = self.pool(x).squeeze(-1)

        logits = self.classifier(x)

        probs = self.softmax(logits)

        return logits, probs


# -------------------------------------------------
# Example run
# -------------------------------------------------

if __name__ == "__main__":

    print("Initializing DNABERT Mutation Model...")

    model = DNABERTMutationModel()

    dummy_sequence = torch.randint(0, 4096, (2, 200))

    logits, probs = model(dummy_sequence)

    print("Logits shape:", logits.shape)
    print("Prediction probabilities:", probs)