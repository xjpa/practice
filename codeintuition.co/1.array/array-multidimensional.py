# Since Python lists are dynamic, they can be extended
# after creation

from typing import List

# 1. Declaring a 2D array of size 2x3 (zeros)
numbers2d: List[List[int]] = [[0 for _ in range(3)] for _ in range(2)]

# 2. Declaring a 3D array of size 2x3x2 (zeros)
numbers3d: List[List[List[int]]] = [[[0 for _ in range(2)] for _ in range(3)] for _ in range(2)]

# 3. Initializing a 2D array
numbers2d_init: List[List[int]] = [
    [1, 2, 3],
    [4, 5, 6]
]

# 4. Initializing a 3D array
numbers3d_init: List[List[List[int]]] = [
    [ [1, 2], [3, 4], [5, 6] ],
    [ [7, 8], [9, 10], [11, 12] ]
]

# 5. Dynamic 2D array
rows: int = 2
cols: int = 3
dynamic2d: List[List[int]] = [[0]*cols for _ in range(rows)]
