# Program 27: Generator function my_range(start, stop, step)
def my_range(start, stop, step):
    if step == 0:
        raise ValueError("step cannot be 0")
    current = start
    while (step > 0 and current < stop) or (step < 0 and current > stop):
        yield current
        current = current + step

for x in my_range(0, 10, 2):
    print(x, end=" ")
