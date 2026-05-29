import unittest
import io
import sys
import os

from utils import is_valid, read_input, print_invalid_order


class TestUtils(unittest.TestCase):
  def test_is_valid_true(self):
    self.assertTrue(is_valid(['2015-02-01', 'S', 'MR']))
    self.assertTrue(is_valid(['2015-02-01', 'L', 'LP']))
    self.assertTrue(is_valid(['2015-02-01', 'M', 'LP']))

  def test_is_valid_false(self):
    self.assertFalse(is_valid(['2015-02-01', 'X', 'MR']))           # invalid size
    self.assertFalse(is_valid(['2015-02-01', 'S', 'XX']))           # invalid carrier
    self.assertFalse(is_valid(['2015-02-01', 'S']))                 # too short
    self.assertFalse(is_valid(['2015-02-01', 'S', 'MR', 'EXTRA']))  # too long
    self.assertFalse(is_valid(['bad-date', 'S', 'MR']))             # bad date format

  def test_read_input(self):
    mock_file = os.path.join(os.path.dirname(__file__), 'mock_files', 'test_input.txt')
    lines = list(read_input(mock_file))

    self.assertIn(['2015-02-01', 'S', 'MR'], lines)
    self.assertIn(['2015-02-01', 'L', 'LP'], lines)
    self.assertIn(['bad-line'], lines)

  def test_print_invalid_order(self):
    order_data = ['2015-02-01', 'CUSP' ]
    captured = io.StringIO()
    sys.stdout = captured
    print_invalid_order(order_data)
    sys.stdout = sys.__stdout__
    output = captured.getvalue()

    self.assertIn('2015-02-01', output)
    self.assertIn('CUSP', output)
    self.assertIn('Ignored', output)

if __name__ == '__main__':
    unittest.main()
