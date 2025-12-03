import time

def pow(n):
	"""Return 2**n, where n is a nonnegative integer."""
	if n == 0:
		return 1
	x = pow(n//2)
	if n%2 == 0:
		return x*x
	return 2*x*x

def sum1(a):
	"""Return the sum of the elements in the list a."""
	n = len(a)
	if n == 0:
		return 0
	if n == 1:
		return a[0]
	return sum1(a[:n//2]) + sum1(a[n//2:])

def sum2(a):
	"""Return the sum of the elements in the list a."""
	return _sum(a, 0, len(a)-1)

def _sum(a, i, j):
	"""Return the sum of the elements from a[i] to a[j]."""
	if i > j:
		return 0
	if i == j:
		return a[i]
	mid = (i+j)//2
	return _sum(a, i, mid) + _sum(a, mid+1, j)

def time_for_functions(N, rep):
    start = time.time()
    for i in range(rep):
        pow(N)
    print('pow', N, (time.time() - start)/rep)
    
    a=[]
    for i in range(0,N):
        a.append(i)
    start = time.time()
    for i in range(rep):
        sum1(a)
    print('sum1', N, (time.time() - start)/rep)
    
    start = time.time()
    for i in range(rep):
        sum2(a)
    print('sum2', N, (time.time() - start)/rep)
    
N = [10, 100, 1000, 10000, 100000, 1000000]
rep=[10000, 10000, 1000, 1000, 100, 10]
for i in range(0, len(N)):
    time_for_functions(N[i], rep[i])
    