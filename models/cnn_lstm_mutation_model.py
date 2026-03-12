import torch
import torch.nn as nn


class AttentionLayer(nn.Module):
    def __init__(self, hidden_dim):
        super(AttentionLayer, self).__init__()
        self.attention = nn.Linear(hidden_dim * 2, 1)

    def forward(self, lstm_output):
        weights = torch.softmax(self.attention(lstm_output), dim=1)
        context = torch.sum(weights * lstm_output, dim=1)
        return context


class GenomicMutationModel(nn.Module):

    def __init__(
        self,
        vocab_size=4096,     # 4^6 possible 6-mers
        embed_dim=128,
        cnn_filters=128,
        lstm_hidden=128,
        num_classes=2
    ):
        super(GenomicMutationModel, self).__init__()

        # Embedding layer
        self.embedding = nn.Embedding(vocab_size, embed_dim)

        # CNN layer
        self.conv1 = nn.Conv1d(embed_dim, cnn_filters, kernel_size=5, padding=2)

        # BiLSTM
        self.lstm = nn.LSTM(
            cnn_filters,
            lstm_hidden,
            batch_first=True,
            bidirectional=True
        )

        # Attention
        self.attention = AttentionLayer(lstm_hidden)

        # Classifier
        self.fc = nn.Linear(lstm_hidden * 2, num_classes)

    def forward(self, x):

        # x shape -> (batch, sequence_length)

        x = self.embedding(x)

        x = x.permute(0, 2, 1)

        x = torch.relu(self.conv1(x))

        x = x.permute(0, 2, 1)

        lstm_out, _ = self.lstm(x)

        context = self.attention(lstm_out)

        output = self.fc(context)

        return output


if __name__ == "__main__":

    model = GenomicMutationModel()

    dummy_input = torch.randint(0, 4096, (4, 200))

    output = model(dummy_input)

    print("Output shape:", output.shape)