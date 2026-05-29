import io
import sys
import unittest

from order import Order
from shipping_rates import SHIPPING_RATES


class TestOrder(unittest.TestCase):
  def test_order_initialization(self):
    order = Order(['2015-02-01', 'S', 'MR'])

    self.assertEqual(order.date, '2015-02-01')
    self.assertEqual(order.size, 'S')
    self.assertEqual(order.carrier, 'MR')
    self.assertEqual(order.base_price, SHIPPING_RATES['MR']['S'])
    self.assertIsNone(order.reduced_price)
    self.assertIsNone(order.discount)

  def test_order_print(self):
    order = Order(['2015-02-01', 'S', 'MR'])
    order.reduced_price = 1.5
    order.discount = 0.5

    captured = io.StringIO()
    sys.stdout = captured
    order.print_order()
    sys.stdout = sys.__stdout__
    output = captured.getvalue()

    self.assertIn('2015-02-01', output)
    self.assertIn('S', output)
    self.assertIn('MR', output)
    self.assertIn('1.50', output)
    self.assertIn('0.50', output)

if __name__ == '__main__':
    unittest.main()
