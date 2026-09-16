def transpose(matrix: list[list[object]]) -> list[list[object]]:
    if not matrix:
        return []

    column_count = len(matrix[0])
    if any(len(row) != column_count for row in matrix):
        raise ValueError("矩阵的每一行长度必须相同")

    return [
        [row[column_index] for row in matrix]
        for column_index in range(column_count)
    ]

source = [[1, 2, 3], [4, 5, 6]]
result = transpose(source)

assert result == [[1, 4], [2, 5], [3, 6]]
assert source == [[1, 2, 3], [4, 5, 6]]
assert transpose([]) == []
assert transpose([[], []]) == []

try:
    transpose([[1, 2], [3]])
except ValueError as error:
    assert "长度" in str(error)
else:
    raise AssertionError("不规则矩阵应抛出ValueError")
