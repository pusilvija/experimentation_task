import unittest

from order import Order
from price_calculator import PriceCalculator


class TestPriceCalculatorObjectOrder(unittest.TestCase):
    def setUp(self):
        self.calc = PriceCalculator()
        self.calc.month = None
        self.calc.discount_balance = 10.0
        self.calc.lp_l_count = 0

    def test_lowest_s_price_discount(self):
        order = Order(['2015-02-01', 'S', 'MR'])
        self.calc.update_monthly_state(order)
        self.calc.calculate_order_price(order)
        self.assertAlmostEqual(order.reduced_price, 1.5, places=2)
        self.assertAlmostEqual(order.discount, 0.5, places=2)

    def test_no_discount_for_m(self):
        order = Order(['2015-02-01', 'M', 'LP'])
        self.calc.update_monthly_state(order)
        self.calc.calculate_order_price(order)
        self.assertAlmostEqual(order.reduced_price, 4.9, places=2)
        self.assertEqual(order.discount, 0)

    def test_third_lp_l_free(self):
        # First two L LP orders
        order1 = Order(['2015-02-01', 'L', 'LP'])
        order2 = Order(['2015-02-01', 'L', 'LP'])
        order3 = Order(['2015-02-01', 'L', 'LP'])
        self.calc.update_monthly_state(order1)
        self.calc.calculate_order_price(order1)
        self.calc.calculate_order_price(order2)
        self.calc.calculate_order_price(order3)
        self.assertAlmostEqual(order3.reduced_price, 0.0, places=2)
        self.assertAlmostEqual(order3.discount, 6.9, places=2)

    def test_discount_balance_limit(self):
        order = Order(['2015-02-01', 'S', 'MR'])
        self.calc.update_monthly_state(order)
        self.calc.discount_balance = 0.1
        self.calc.calculate_order_price(order)
        self.assertAlmostEqual(order.discount, 0.1, places=2)
        self.assertAlmostEqual(order.reduced_price, 1.9, places=2)
        self.assertEqual(self.calc.discount_balance, 0.0)

    def test_month_reset(self):
        order1 = Order(['2015-02-01', 'S', 'MR'])
        order2 = Order(['2015-03-01', 'S', 'MR'])
        self.calc.update_monthly_state(order1)
        self.calc.calculate_order_price(order1)
        self.calc.update_monthly_state(order2)
        self.assertEqual(self.calc.discount_balance, 10.0)
        self.assertEqual(self.calc.lp_l_count, 0)

if __name__ == '__main__':
    unittest.main()
