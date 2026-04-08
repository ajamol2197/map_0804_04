# 1
roy = [0, 1, 2, 3]
print(roy)

a = list(map(lambda d: d + 10, roy))
print(a)

# 2
roy = ["x", "y", "z"]
print(roy)

a = list(map(lambda d: f'harf: {d}', roy))
print(a)

# 3
roy = [50, 100, 150]
print(roy)

a = list(map(lambda d: d / 2, roy))
print(a)

# 4
roy = ["5", "6", "7"]
print(roy)

a = list(map(lambda d: int(d) * d, roy))
print(a)

# 5
roy = [8, 9, 10]
print(roy)

a = list(map(lambda d: d ** 2, roy))
print(a)

# 6
roy = ["hi", "hello"]
print(roy)

a = list(map(lambda d: len(d) + 1, roy))
print(a)

# 7
roy = [12, 24, 36]
print(roy)

a = list(map(lambda d: d / 12, roy))
print(a)

# 8
roy = ["A", "B", "C"]
print(roy)

a = list(map(lambda d: d.lower(), roy))
print(a)

# 9
roy = [3, 5, 7]
print(roy)

a = list(map(lambda d: d * 10, roy))
print(a)

# 10
roy = ["1", "2", "3"]
print(roy)

a = list(map(lambda d: int(d) + 100, roy))
print(a)
