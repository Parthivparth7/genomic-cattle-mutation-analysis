"""
GPU Accelerated DNABERT Mutation Model
"""

import torch
import torch.nn as nn


class DNABERTMutationModel(nn.Module):

    def __init__(self, vocab_size=4096, embed_dim=256):

        super().__init__()

        self.embedding = nn.Embedding(vocab_size, embed_dim)

        self.transformer = nn.TransformerEncoder(
            nn.TransformerEncoderLayer(
                d_model=embed_dim,
                nhead=8,
                batch_first=True
            ),
            num_layers=4
        )

        self.attention = nn.Linear(embed_dim, 1)

        self.classifier = nn.Linear(embed_dim, 2)

    def forward(self, x):

        x = self.embedding(x)

        x = self.transformer(x)

        attn_weights = torch.softmax(self.attention(x), dim=1)

        x = torch.sum(attn_weights * x, dim=1)

        logits = self.classifier(x)

        return logits