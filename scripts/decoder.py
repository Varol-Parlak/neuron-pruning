"""Fixed-shape one-token CUDA graph. Each batch prefills a fresh context."""
import torch
from transformers import StaticCache

from engine import EOS

BATCH = 24
CAPACITY = 512


class Decoder:
    def __init__(self, model):
        self.model = model
        self.cache = StaticCache(config=model.config, max_cache_len=CAPACITY)
        self.slots = torch.arange(CAPACITY, device=model.device)
        self.cursor = torch.zeros(1, dtype=torch.long, device=model.device)
        self.left = torch.zeros(BATCH, 1, dtype=torch.long, device=model.device)
        self.token = torch.zeros_like(self.left)
        self.graph = None

    def step(self):
        allowed = (self.slots >= self.left) & (self.slots <= self.cursor)
        result = self.model(input_ids=self.token, position_ids=self.cursor-self.left,
                            cache_position=self.cursor, past_key_values=self.cache, use_cache=True,
                            attention_mask={"full_attention": allowed[:, None, None, :]}, logits_to_keep=1)
        return result.logits[:, -1].argmax(-1, keepdim=True)

    def capture(self):
        side = torch.cuda.Stream()
        side.wait_stream(torch.cuda.current_stream())
        with torch.cuda.stream(side):
            for _ in range(3):
                self.step()
        torch.cuda.current_stream().wait_stream(side)
        self.graph = torch.cuda.CUDAGraph()
        with torch.cuda.graph(self.graph, stream=side):
            self.next_token = self.step()

    @torch.inference_mode()
    def decode(self, inputs, limit):
        n, width = inputs.input_ids.shape
        if n > BATCH or width+limit > CAPACITY:
            raise ValueError("Batch exceeds static cache")
        # Replicate the last row in the short final batch. Discard these rows on output.
        idx = torch.arange(BATCH, device=self.model.device).clamp_max(n-1)
        self.left.copy_(width-inputs.attention_mask.sum(1, keepdim=True)[idx])
        positions = self.slots[:width]
        allowed = ((self.slots >= self.left)[:, None, :] &
                   (self.slots[None, :] <= positions[:, None]))
        # Old cache entries lie outside the current causal mask. Clear them as an
        # extra isolation check, including any padding from the previous batch.
        self.cache.reset()
        result = self.model(input_ids=inputs.input_ids[idx], position_ids=(positions-self.left).clamp_min(0),
                            attention_mask={"full_attention": allowed[:, None, :, :]},
                            cache_position=positions, past_key_values=self.cache, use_cache=True, logits_to_keep=1)
        self.token.copy_(result.logits[:, -1].argmax(-1, keepdim=True))
        self.cursor.fill_(width)
        if self.graph is None:
            self.capture()
        tokens = [self.token[:n, 0].clone()]
        finished = (tokens[0] == EOS[0]) | (tokens[0] == EOS[1])
        for i in range(1, limit):
            if (i <= 5 or i % 8 == 0) and bool(finished.all()):
                break
            self.graph.replay()
            self.token.copy_(self.next_token)
            self.cursor.add_(1)
            tokens.append(self.token[:n, 0].clone())
            finished |= (tokens[-1] == EOS[0]) | (tokens[-1] == EOS[1])
        return torch.stack(tokens, dim=1)
