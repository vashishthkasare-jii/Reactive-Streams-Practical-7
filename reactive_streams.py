import rx
from rx import operators as op

numbers = rx.from_iterable([1, 2, 3, 4, 5])

# 1. map
numbers.pipe(op.map(lambda n: n * 2)).subscribe(lambda n: print("map():", n))

# 2. filter
numbers.pipe(op.filter(lambda n: n % 2 == 0)).subscribe(lambda n: print("filter():", n))

# 3. flatMap
numbers.pipe(op.flat_map(lambda n: rx.from_iterable([n, n * 10]))).subscribe(lambda n: print("flatMap():", n))

# 4. reduce
numbers.pipe(op.reduce(lambda acc, n: acc + n, 0)).subscribe(lambda s: print("reduce():", s))

# 5. merge
rx.merge(rx.from_iterable([1, 3, 5]), rx.from_iterable([2, 4, 6])).subscribe(lambda n: print("merge():", n))

# 6. zip
rx.zip(
    rx.from_iterable(['A', 'B', 'C']),
    rx.from_iterable([1, 2, 3])
).pipe(
    op.map(lambda pair: f"{pair[0]}{pair[1]}")
).subscribe(lambda s: print("zip():", s))

# 7. concat
rx.concat(rx.from_iterable([1, 3, 5]), rx.from_iterable([2, 4, 6])).subscribe(lambda n: print("concat():", n))
