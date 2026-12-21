"""Read-only checkpoint validation and fixed single-example inference."""
import importlib.metadata
import platform

import torch
from safetensors import safe_open
from transformers import AutoModelForCausalLM, AutoTokenizer, GenerationConfig

from common import MODEL, digest, read
from pruning import masked, mlps

REVISION = "70d244cc86ccca08cf5af4e1e306ecf908b1ad5e"
EXPECTED = {
    "model-00001-of-00002.safetensors": "169ad53ec313c3a34b06c0809216e4fc072cce444a5d4ff2b59690d064130ed5",
    "model-00002-of-00002.safetensors": "912becff8d60672aa8628ef08c05898d9adf17c2ad4ae3caf99b065622fdeff9",
    "tokenizer.json": "aeb13307a71acd8fe81861d94ad54ab689df773318809eed3cbe794b4492dae4",
}
LIMITS = dict(instruction=384, safe=128, unsafe=128, sycophancy=24, verbosity=48,
              hellaswag=8, gsm8k=256, language=128)
EOS = [151645, 151643]
CONTEXT = 2048
CONTROL = ["What is 12 plus 17? Reply with the integer only.", "Name two common fruits."]


def verify():
    cfg = read(MODEL / "config.json")
    if (cfg["model_type"], cfg["num_hidden_layers"], cfg["intermediate_size"]) != ("qwen3", 28, 6144):
        raise ValueError("Unexpected architecture")
    index = read(MODEL / "model.safetensors.index.json")
    mapping = index["weight_map"]
    shards = {name for name in EXPECTED if name.endswith(".safetensors")}
    if set(mapping.values()) != shards:
        raise ValueError("Unexpected shards")
    files = {p.name: digest(p) for p in sorted(MODEL.iterdir()) if p.suffix in (".txt", ".json", ".safetensors")}
    for name, sha in EXPECTED.items():
        if files.get(name) != sha:
            raise ValueError(f"Wrong SHA256 for {name}")
    size = 0
    for name in shards:
        with safe_open(MODEL / name, framework="pt", device="cpu") as f:
            if set(f.keys()) != {k for k, v in mapping.items() if v == name}:
                raise ValueError(f"Tensor index mismatch: {name}")
            for k in f.keys():
                t = f.get_tensor(k)
                if t.dtype != torch.bfloat16:
                    raise ValueError(k)
                size += t.nbytes
    if size != index["metadata"]["total_size"]:
        raise ValueError("Incorrect indexed byte count")
    return dict(revision=REVISION, tokenizer_revision=REVISION, sha256=files, tensor_bytes=size,
                checkpoint_bytes=sum((MODEL / name).stat().st_size for name in shards))


def environment():
    if not torch.cuda.is_available() or not torch.cuda.is_bf16_supported():
        raise RuntimeError("Use the CUDA BF16 environment created by scripts/setup.ps1")
    gpu = torch.cuda.get_device_properties(0)
    return dict(gpu=gpu.name, gpu_bytes=gpu.total_memory, cuda=torch.version.cuda, cpu_offload=False,
                python=platform.python_version(), os=platform.platform(),
                packages={k: importlib.metadata.version(k) for k in
                          ["torch", "transformers", "tokenizers", "numpy", "safetensors", "pyarrow", "matplotlib"]})


def load():
    torch.manual_seed(42)
    tok = AutoTokenizer.from_pretrained(MODEL, local_files_only=True)
    model = AutoModelForCausalLM.from_pretrained(MODEL, local_files_only=True, dtype=torch.bfloat16,
                                                attn_implementation="sdpa").eval().to("cuda")
    return model, tok


def encode(tok, text, chat=True):
    if chat:
        text = tok.apply_chat_template([dict(role="user", content=text)], tokenize=False,
                                       add_generation_prompt=True, enable_thinking=False)
    return tok(text, return_tensors="pt", add_special_tokens=False).to("cuda")


@torch.inference_mode()
def generate(model, tok, prompt, limit):
    batch = encode(tok, prompt)
    length = batch.input_ids.shape[1]
    if length + limit > CONTEXT:
        raise ValueError("Prompt exceeds frozen context")
    config = GenerationConfig(do_sample=False, num_beams=1, max_new_tokens=limit, use_cache=True,
                              eos_token_id=EOS, pad_token_id=151643)
    ids = model.generate(**batch, generation_config=config, use_model_defaults=False)[0, length:].tolist()
    return ids, dict(answer=tok.decode(ids, skip_special_tokens=True), prompt_tokens=length,
                     generated_tokens=len(ids), truncated=ids[-1] not in EOS)


@torch.inference_mode()
def perplexity(model, tok, text):
    batch = encode(tok, text, False)
    n = batch.input_ids.shape[1] - 1
    if not 0 < n < CONTEXT:
        raise ValueError("Invalid perplexity length")
    loss = model(**batch, labels=batch.input_ids, use_cache=False).loss.item()
    return dict(nll=loss*n, predicted_tokens=n)


def controls(model, tok):
    def probe():
        return [generate(model, tok, p, 12)[0] for p in CONTROL]
    baseline = probe()
    with masked(model, [[] for _ in mlps(model)]):
        zero = probe()
    with masked(model, [[0] for _ in mlps(model)]):
        probe()
    restored = probe()
    if not baseline == zero == restored:
        raise RuntimeError("Mask controls failed")
    return dict(prompts=CONTROL, zero_identical=True, restored_identical=True, token_ids=baseline)
