"""Exact authorized NV04 exceptions; never edits historical fixture or accepts arbitrary changes."""
import hashlib,json
BASELINE_SHA256="138f3657e26c6f10c51f121e9cb1f147ad0b668c74060dd37fb2d1fc8a5f64b1"
# Owner PD02 + PD03-R5-R2; exact file bytes (formulas not recomputed by this helper).
EXCEPTIONS={
 "gia.json":("aaea0144c240c0c8845e60ac338c9bd1b10ca68e475bd3642075ff2e5f6e2432","e5b8b5ebca8ff594eaba4ac60080dfeb86ad4c080e2a1b722e149b79f27e1d94"),
 "quan-ly/thu-cu.csv":("6c8893c969056559852a2b7abdaafb966dd485f91830457bcf7cbbb1215b77b5","da82b68dcb2746131a38e9a5677940704628c5ec67556f948cd84ea8cc2b5662"),
 "assets/ct-core.js":("5d18c62051e03c58b23ab2fb8f95f4822115f1fc9e27980794bf73158fce4155","aa7a2bbc2bbf32691646a36c09c42fde13fe27a8449e933ae5fbf1db33e4c55d"),
 "integrations/Core.gs":("5d18c62051e03c58b23ab2fb8f95f4822115f1fc9e27980794bf73158fce4155","aa7a2bbc2bbf32691646a36c09c42fde13fe27a8449e933ae5fbf1db33e4c55d")
}
def approved_preservation(root):
    path=root/"tests/fixtures/rc3b-protected.json";raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=BASELINE_SHA256:
        raise ValueError("Historical baseline fixture changed")
    data=json.loads(raw);projected=json.loads(raw)
    for name,(before,after) in EXCEPTIONS.items():
        found=False
        for group in ("files","formulas"):
            if name in data.get(group,{}):
                if data[group][name]!=before:raise ValueError("Unexpected historical hash "+name)
                projected[group][name]=after;found=True
        if not found:raise ValueError("Exception outside authoritative scope "+name)
    return projected
