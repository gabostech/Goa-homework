1def paperwork(n, m):
    if n < 0 or m < 0:
        return 0
    return n * m



2def boolean_to_string(b):
    return str(b)




3def maps(a):
    return [x * 2 for x in a]



5def find_average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

