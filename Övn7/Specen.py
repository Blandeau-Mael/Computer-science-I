#the endrojekt will be named statlib

'''
Package statlib provides tools for calculating descriptive statistics for n-dimensional datapoints.

Statlib is a Python library that helps you analyze numerical data. This data is formatted as a list of vectors(array). 
It offers essential statistical functions that you can use without the need to call multiple functions.


Statlib is a small library built for cases where you want statistical analysis of lists of n-dimensional datapoints(array) without large libraries. 
The aim is to have a library fast enough for medium scale tasks while remaining simple so that the programmer can extend on it.
It offers essential statistical functions such as mean, median, variance, standard deviation, correlation, and linear regression.

'''

#Data that is almost everywhere is designed to be a list of arrays, where all the arrays have the same lenght, otherwise we might run into problems
#I might write a function that checks the format of the list, and otherwise returns that it is an input format error

def mean(data):
    '''Calculate the arithmetic mean vector (average) of a list of vectors.'''

def median(data):
    ''' Compute the median (middle value) of a list of vectors, returns vector (median x, median y)'''
    
def covariance(data):
    '''Calculate the covariance of a list of vectors. OBS: should be 0 or close if it is independent variables.'''
    
def variance(data):
    '''Calculate the population variance of a list of vectors'''

def std_dev(data):
    '''Calculate standard deviation.'''

def correlation(data):
    '''Calculate the Pearson correlation coefficient between n-datasets in a list of arrays.'''

def linear_regression(x, y):
    '''Calculate the coefficients for a linear regression of the list of vectors.'''