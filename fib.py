

def fib(n, mem={}):
    if n == 0 or n == 1:
        return 1

    if n in mem:
        f = mem[n]
    else:
        f = fib(n-1, mem) + fib(n-2, mem)

    mem[n] = f

    return f

print(fib(300))