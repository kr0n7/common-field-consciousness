#!/usr/bin/env python3
"""Convert a remote BF16 GGUF (Hugging Face) to a local Q8_0 GGUF tensor by tensor, without downloading the whole file.
Useful when the BF16 file does not fit on disk (e.g. 64 GB for 32B). Usage: stream_q8.py URL OUT.gguf"""
import os, subprocess, sys, tempfile
import numpy as np
import gguf
from gguf import GGUFReader, GGUFWriter, GGMLQuantizationType as Q, GGUFValueType as V

url, out = sys.argv[1], sys.argv[2]


def fetch(a, b):  # bytes [a, b)
    for _ in range(8):
        r = subprocess.run(["curl", "-sfL", "--retry", "5", "-r", f"{a}-{b-1}", url], capture_output=True)
        if r.returncode == 0 and len(r.stdout) == b - a:
            return r.stdout
    raise RuntimeError(f"range {a}-{b} failed")


size = int(subprocess.run(["curl", "-sIL", url], capture_output=True, text=True).stdout.lower()
           .split("content-length:")[-1].split()[0])
head = fetch(0, 64 << 20)
tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".gguf", dir=os.path.dirname(os.path.abspath(out)))
tmp.write(head); tmp.truncate(size); tmp.close()  # sparse file: only the header uses disk
rd = GGUFReader(tmp.name)
arch = rd.fields["general.architecture"].contents()
w = GGUFWriter(out, arch)
for name, f in rd.fields.items():
    if name.startswith("GGUF.") or name == "general.architecture" or name == "general.file_type":
        continue
    vt = f.types[0]
    sub = f.types[-1] if vt == V.ARRAY else None
    w.add_key_value(name, f.contents(), vt, sub)
w.add_file_type(gguf.LlamaFileType.MOSTLY_Q8_0)
plan = []
for t in rd.tensors:
    shape = tuple(int(x) for x in reversed(t.shape))  # numpy shape
    q8 = t.tensor_type == Q.BF16 and len(shape) >= 2 and shape[-1] % 32 == 0
    n = int(np.prod(shape))
    if q8:
        w.add_tensor_info(t.name, shape, np.dtype(np.float32), n // 32 * 34, raw_dtype=Q.Q8_0)
    else:
        w.add_tensor_info(t.name, shape, np.dtype(np.float32), n * 4)
    plan.append((t, shape, q8))
w.write_header_to_file(); w.write_kv_data_to_file(); w.write_ti_data_to_file()
for i, (t, shape, q8) in enumerate(plan):
    a = int(t.data_offset); raw = fetch(a, a + int(t.n_bytes))
    if t.tensor_type == Q.BF16:
        x = (np.frombuffer(raw, dtype=np.uint16).astype(np.uint32) << 16).view(np.float32).reshape(shape)
    elif t.tensor_type == Q.F32:
        x = np.frombuffer(raw, dtype=np.float32).reshape(shape)
    elif t.tensor_type == Q.F16:
        x = np.frombuffer(raw, dtype=np.float16).astype(np.float32).reshape(shape)
    else:
        raise ValueError(f"unsupported type {t.tensor_type} in {t.name}")
    w.write_tensor_data(gguf.quants.quantize(x, Q.Q8_0) if q8 else np.ascontiguousarray(x, dtype=np.float32))
    if i % 25 == 0:
        print(f"{i+1}/{len(plan)} {t.name}", flush=True)
w.close(); os.unlink(tmp.name)
print("done", out)
