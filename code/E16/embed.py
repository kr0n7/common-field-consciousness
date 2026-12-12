"""all-MiniLM-L6-v2 sentence embeddings with the ONNX export from the same Hugging Face repo
(no torch needed): mean pooling over tokens, L2 normalisation, max 256 tokens."""
import os, numpy as np
from huggingface_hub import hf_hub_download
import onnxruntime as ort
from tokenizers import Tokenizer

REPO = "sentence-transformers/all-MiniLM-L6-v2"
REV = os.environ.get("E16_MODEL_REV", "1110a243fdf4706b3f48f1d95db1a4f5529b4d41")


def embed(texts, batch=64):
    tok = Tokenizer.from_file(hf_hub_download(REPO, "tokenizer.json", revision=REV))
    tok.enable_truncation(256); tok.enable_padding()
    sess = ort.InferenceSession(hf_hub_download(REPO, "onnx/model.onnx", revision=REV), providers=["CPUExecutionProvider"])
    names = [i.name for i in sess.get_inputs()]
    out = []
    for i in range(0, len(texts), batch):
        enc = tok.encode_batch(texts[i:i + batch])
        ids = np.array([e.ids for e in enc], dtype=np.int64); am = np.array([e.attention_mask for e in enc], dtype=np.int64)
        feed = {"input_ids": ids, "attention_mask": am}
        if "token_type_ids" in names:
            feed["token_type_ids"] = np.zeros_like(ids)
        h = sess.run(None, feed)[0]
        v = (h * am[..., None]).sum(1) / am.sum(1, keepdims=True)
        out.append(v / np.linalg.norm(v, axis=1, keepdims=True))
    return np.vstack(out)
