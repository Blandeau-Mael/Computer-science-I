import Statlib
import unittest

class TestStatlib(unittest.TestCase):
    
    '''The following 5 tests test format_check'''
    
    def test_format_check_valid(self):
        '''Tests that format_check returns True for correctly formatted data'''
        valid_data = [[1.0, 2.0, 3.0],[4.0, 5.0, 6.0],[7.0, 8.0, 9.0]]
        self.assertTrue(Statlib.format_check(valid_data))

    def test_format_check_invalid_type(self):
        '''Tests that when data is not a list there is type error'''
        invalid_data_type = "not a list"
        with self.assertRaises(TypeError):
            Statlib.format_check(invalid_data_type)
            
    def test_format_check_non_numeric_list(self):
        '''Tests that when we have non vector elements in the list'''
        invalid_data_non_numeric = [[1, 2], [3, 4], 1]
        with self.assertRaises(TypeError):
            Statlib.format_check(invalid_data_non_numeric)

    def test_format_check_empty(self):
        '''Tests that when the data list is emty there is a value error'''
        invalid_data_empty = []
        with self.assertRaises(ValueError):
            Statlib.format_check(invalid_data_empty)

    def test_format_check_unequal_lengths(self):
        '''Tests that when not all vectors have the same lenght we get a Value error'''
        invalid_data_shapes = [[1, 2], [3, 4, 5]]
        with self.assertRaises(ValueError):
            Statlib.format_check(invalid_data_shapes)

    def test_format_check_non_numeric_vector(self):
        '''Tests that when we have non numeric values in the vectors'''
        invalid_data_non_numeric = [[1, 2], [3, "a"]]
        with self.assertRaises(TypeError):
            Statlib.format_check(invalid_data_non_numeric)

    def test_mean(self):
        '''Tests that the mean function returns the correct value'''
        data = [[1.0, 2.0, 3.0],[4.0, 5.0, 6.0],[7.0, 8.0, 9.0]]
        result = Statlib.mean(data)
        self.assertEqual(result, [4.0, 5.0, 6.0])

    def test_median(self):
        '''Tests that the median function returns the correct value'''
        data = [[1.0, 2.0, 3.0],[4.0, 5.0, 6.0],[7.0, 8.0, 9.0]]
        result = Statlib.median(data)
        self.assertEqual(result, [4.0, 5.0, 6.0])

    def test_variance_vector(self):
        '''Tests that the variance function returns the correct answer'''
        data = [[1.0, 2.0, 3.0],[4.0, 5.0, 6.0],[7.0, 8.0, 9.0]]
        result = Statlib.variance_vector(data)
        self.assertEqual(result, [6.0, 6.0, 6.0])

    def test_total_variance(self):
        '''Tests that the variance function returns the correct answer'''
        data = [[1.0, 2.0, 3.0],[4.0, 5.0, 6.0],[7.0, 8.0, 9.0]]
        result = Statlib.total_variance(data)
        self.assertEqual(result, 18.0)

    def test_covariance(self):
        '''Tests that the covariance function returns the correct answer. It also checks that the matrix is symmetrical'''
        data = [[1.0, 2.0, 3.0],[4.0, 5.0, 6.0],[7.0, 8.0, 9.0]]
        cov = Statlib.covariance(data)
        expected = [[6.0, 6.0, 6.0],[6.0, 6.0, 6.0],[6.0, 6.0, 6.0]]
        self.assertEqual(cov, expected)
        self.assertEqual(cov[1][0], cov[0][1])

    def test_distance_matrix(self):
        '''Tests that the distance function returns the correct answer that we calculated numerically. 
        It also checks that the matrix is symmetric and the diagonal is zero.'''
        data = [[1.0, 2.0, 3.0],[4.0, 5.0, 6.0],[7.0, 8.0, 9.0]]
        dist = Statlib.distance_matrix(data)
        self.assertAlmostEqual(dist[0][1], 5.196, places=3)
        self.assertAlmostEqual(dist[0][2], 10.392, places=3)
        self.assertEqual(dist[1][0], dist[0][1])
        self.assertEqual(dist[0][0], 0.0)

if __name__ == '__main__':
    unittest.main()