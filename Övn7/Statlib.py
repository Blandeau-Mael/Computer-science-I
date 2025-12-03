'''
Statlib provides tools for calculating descriptive statistics for n-dimensional datapoints.

Statlib is a Python library that helps you analyze numerical data. This data is formatted as a list (lenght m) of vectors(array) of lenght n. 
It offers essential statistical functions that you can use without the need to call multiple functions or the need for larger mathematical libraries.

Statlib is a small library built for cases where you want statistical analysis of lists of n-dimensional datapoints(array) without large libraries. 
The aim is to have a library fast enough for medium scale tasks while remaining simple so that the programmer can extend on it.
It offers essential statistical functions such as mean, median, variance, correlation, and distance.
The data is designed to be a list of arrays, where all the arrays have the same lenght, otherwise format check returns an issue.
'''

#In the following code n is always the dimension of the vectors and m is how many vactors we have.

def format_check(data):
    '''This function checks that data is a list of vectors (lists or tuples) of equal length. Otherwise it raises errors.
    Args: data
    Returns: True
    Raises: 
    TypeError if data is not a list
    ValueError if list is empty
    TypeError if the list does not contain only vectors
    ValueError if the vectors have different lenghts
    TypeError if the data in the vectors is not int or float
    Time complexity: O(n*m) - it goes through all elements
    '''
    if not isinstance(data, list):
        raise TypeError("Data must be a list.")
    if not data:
        raise ValueError("Data list is empty.")
    
    length = None
    for i, vec in enumerate(data):
        if not isinstance(vec, (list, tuple)):
            raise TypeError(f"Item at index {i} is not a list or tuple.")
        if length is None:
            length = len(vec)
        elif len(vec) != length:
            raise ValueError(f"Item at index {i} has a different length.")
        
        for j, val in enumerate(vec):
            if not isinstance(val, (int, float)):
                raise TypeError(f"Value at data[{i}][{j}] is not an int or float.")
    
    return True
  
def mean(data):
    '''Calculate the arithmetic mean vector (average) of a list of vectors.
    Args: data, list of vectors
    Returns: the arithmetic mean vector
    Time complexity: O(n*m) - it goes through all elements
    '''
    while format_check(data):
        m = len(data)
        n = len(data[0])
        sum_vector = [0.0] * n

        for vector in data:
            for i in range(n):
                sum_vector[i] += vector[i]

        mean = [x / m for x in sum_vector]
        return mean

def median(data):
    ''' Compute the median (middle value) of a list of vectors.
    Args: data, list of vectors
    Returns: the median vector
    Time complexity: O(m*n*logn) - n*logn comes from sorted
    '''
    while format_check(data):
        m = len(data)
        n = len(data[0])
        transpose = [[vector[i] for vector in data] for i in range(n)]
        medians = []
        
        for values in transpose:
            sorted_vals = sorted(values)
            mid = m // 2
            if m % 2 == 0:
                median = (sorted_vals[mid - 1] + sorted_vals[mid]) / 2
            else:
                median = sorted_vals[mid]
            medians.append(median)
        return medians
    
def variance_vector(data):
    '''Calculate the population variance of a list of vectors
    Args: data, list of vectors
    Returns: the variance vector
    Time complexity: O(n*m) - it goes through all elements
    '''
    while format_check(data):
        m = len(data)
        n = len(data[0])
        means = mean(data)
        
        variances = []
        for i in range(n):
            var = sum((vector[i] - means[i]) ** 2 for vector in data) / m
            variances.append(var)
        return variances
    
def total_variance(data):
    '''Calculate the total population variance across all dimensions.
    Args: data, list of vectors
    Returns: int of total variance
    Time complexity: O(n*m) - same as variance'''
    return sum(variance_vector(data))

def covariance(data):
    '''Calculate the covariance matrix of a list of vectors.
    Args: data, list of vectors
    Returns: n x n covariance matrix
    Time complexity: O(n^2 * m) - it loops over n twice, then sums over m.
    '''
    while format_check(data):
        m = len(data)      
        n = len(data[0])  
        transpose_matrix = [[vector[i] for vector in data] for i in range(n)]
        means = mean(data)
        
        cov_matrix = []
        for i in range(n):
            row = []
            for j in range(n):
                cov = sum((transpose_matrix[i][k] - means[i]) * (transpose_matrix[j][k] - means[j]) for k in range(m) ) / m
                row.append(cov)
            cov_matrix.append(row)
        
        return cov_matrix

def euclidean_distance(vec1, vec2):
    '''Compute the Euclidean distance between two vectors. Help function for distance_matrix.
    Args: 2 vectors
    Return: int of distance between them
    Time complexity is O(n) - where n is the lenght of the vectors
    '''
    total = 0.0
    for i in range(len(vec1)):
        diff = vec1[i] - vec2[i]
        total += diff * diff
    return total ** 0.5

def distance_matrix(data):
    '''Compute the distance matrix for the list of vectors (pairwise Euclidean distances)
    Args: data, list of vectors
    Returns: m x m symetric distance matrix
    Time complexity is O(n * m^2) - it loops over m twice, then does an O(n) operation.
    '''
    while format_check(data):
        m = len(data)
        dist_matrix = [[0.0 for _ in range(m)] for _ in range(m)]
        
        for i in range(m):
            for j in range(i + 1, m):
                dist = euclidean_distance(data[i], data[j]) #O(n)
                dist_matrix[i][j] = dist
                dist_matrix[j][i] = dist
        
        return dist_matrix