import numpy as np
import time

# NumPy配列の作成 (4x4行列)
A_np = np.array([[2, 1, 3, 4],
                 [1, 2, 1, 3],
                 [3, 1, 2, 1],
                 [4, 3, 1, 2]])

# 行列式の計算と実行時間の計測
start_time = time.perf_counter_ns()
res_lib = np.linalg.det(A_np)
end_time = time.perf_counter_ns()

print(f"ライブラリの結果: {res_lib}")
print(f"実行時間: {end_time - start_time} ナノ秒")
