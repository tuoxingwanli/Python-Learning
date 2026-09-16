import numpy as np

def normalize_rows(matric: np.ndarray) -> np.ndarray:
    values = np.asarray(matric, dtype=np.float32)
    norms = np.linalg.norm(values, axis=1, keepdims=True)
    if np.any(norms == 0) or not np.isfinite(values).all():
        raise ValueError("Embedding韩零向量或非有限值")
    return values / norms


def retrieve(query: np.ndarray,document_matric: np.ndarray, k: int) -> np.ndarray:
    query_row = normalize_rows(np.asarray(query).reshape(1, -1))[0]
    docs = normalize_rows(document_matric)
    scores = docs @ query_row
    return np.argsort(-scores, king="stable")[:k]