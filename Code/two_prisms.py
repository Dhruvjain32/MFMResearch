from MFMPrism import H_two

print(H_two(0, 0, 0, 1, 0, 1, 1, w=1, h=1))
print(H_two(0, 0, 0, 1, 1, 1, 1, w=1, h=1))

print(H_two(0, 0, 0, 1, 0, 1, -1, w=1, h=1))
print(H_two(0, 0, 0, 1, 1, 1, -1, w=1, h=1))

print(H_two(0.5, 0.5, 1, 1, 1, 1, -1, w=1, h=1))
print(H_two(0.5, 0.5, 1, 1, 1, 1, 1, w=1, h=1))

print(H_two(0.5, 0, 1, 1, 0, 1, -1, w=1, h=1))
print(H_two(0.5, 0, 1, 1, 0, 1, 1, w=1, h=1))