def get_determinant(matrix):
  # 行列のサイズを取得
  n = len(matrix)

  for row in matrix:
    if len(row) != n:
      raise ValueError("行列は正方行列である必要があります。")

  # 1. ベースケース: 1x1 行列
  if n == 1:
    return matrix[0][0]
  # 2. ベースケース: 2x2
  if n == 2:
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
  # 3. 余因子展開
  det = 0
  for j in range(n):
    minor = [row[:j] + row[j + 1:] for row in matrix[1:]]

    sign = 1 if j % 2 == 0 else -1

    det += sign * matrix[0][j] * get_determinant(minor)

  return det

if __name__ == "__main__":
  import time

  A = [
      [2, 1, 3, 4],
      [1, 2, 1, 3],
      [3, 1, 2, 1],
      [4, 3, 1, 2]
  ]

  start_time = time.perf_counter_ns()
  result = get_determinant(A)
  end_time = time.perf_counter_ns()

  print(f"行列式の結果: {result}")
  print(f"実行時間: {end_time - start_time} ナノ秒")
