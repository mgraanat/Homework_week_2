def unique_in_order(order):
    def generator():
        prev = object()
        for element in order:
            if element != prev:
                yield element
                prev = element
    return list(generator())

result1 = unique_in_order([1, 1, 2, 2, 3, 1, 1])
result2 = unique_in_order("AAAABBBCCDAABBB")
result3 = unique_in_order("xyzzz")

print(result1)
print(result2)
print(result3)
