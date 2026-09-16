import numpy as np

x = np.array(
    [[1, 2, 3],
    [4, 5, 6]],
    dtype=np.float32
)

assert x.shape == (2, 3)
assert x.ndim == 2
assert x.size == 6
assert x.dtype == np.float32
assert x.itemsize == 4

# ---------------------------------
intergers = np.array([1, 2, 3], dtype=np.int32)
floats = intergers.astype(np.float32)
assert floats.dtype == np.float32

# ---------------------------------
x = np.arrange(6)
view = x[1:4]
copy = x[[1, 2, 3]]

view[0] = 99
assert x[1] == 99
copy[0] = -1
assert x[1] == 99

# --------------------------------
scores = np.array([[80, 90, 70], [60, 75, 85]], dtype=np.float32)
per_student = scores.mean(axis=1)
per_subject = scores.mean(axis=0)
keep = scores.mean(axis=0)
keep = scores.mean(axis=1, keepdims=True)

# --------------------------------
x = np.array([[1.0, 10.0], [3.0, 14.0], [5.0, 18.0]])
mean = x.mean(axis=0, keepdims=True)       # (1, 2)
std = x.std(axis=0, keepdims=True)         # (1, 2)
standardized = (x - mean) / np.where(std == 0, 1.0, std)

# --------------------------------
a = np.array([[1.0, 2.0], [3.0, 4.0]])
b = np.array([[5.0, 6.0], [7.0, 8.0]])

elementwise = a * b
matrix_product = a @ b
dot = np.dot(np.array([1.0, 2.0]), np.array([3.0, 4.0]))

assert elementwise.shape == (2, 2)
assert matrix_product.shape == (2, 2)
assert dot == 11.0

# --------------------------------
def stable_softmax(logits: np.ndarray, axis: int = -1) -> np.ndarray:
    if logits.size == 0:
        raise ValueError("logits不能为空")
    shifted = logits - np.max(logits, axis=axis, keepdims=True)
    exp = np.exp(shifted)
    return exp / exp.sum(axis=axis, keepdims=True)

# -------------------------------
def cosine_scores(query: np.ndarray, documents: np.ndarray) -> np.ndarray:
    if query.ndim != 1 or documents.ndim != 2:
        raise ValueError("query应为1维，documents应为2维")
    if documents.shape[1] != query.shape[0]:
        raise ValueError("向量维度不一致")

    query_norm = np.linalg.norm(query)
    document_norms = np.linalg.norm(documents, axis=1)
    if query_norm == 0 or np.any(document_norms == 0):
        raise ValueError("零向量没有定义良好的余弦相似度")
    return (documents @ query) / (document_norms * query_norm)
