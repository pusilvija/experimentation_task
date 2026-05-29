import unittest
from unittest.mock import patch, MagicMock

from order_manager import OrderManager


class TestOrderManager(unittest.TestCase):
  @patch('order_manager.read_input')
  @patch('order_manager.is_valid')
  @patch('order_manager.PriceCalculator')
  @patch('order_manager.Order')
  @patch('order_manager.print_invalid_order')
  def test_process_orders_happy_path(self, mock_print_invalid, mock_order_cls, mock_calc_cls, mock_is_valid, mock_read_input):
    mock_read_input.return_value = ['teisingi_duomenys']
    mock_is_valid.return_value = True
    mock_calc = MagicMock()
    mock_calc_cls.return_value = mock_calc
    mock_order = MagicMock()
    mock_order_cls.return_value = mock_order
    mock_calc.calculate_order_price.return_value = mock_order
    manager = OrderManager()
    manager.process_orders_from_file('fake_path.txt')

    mock_calc.update_monthly_state.assert_called_once_with(mock_order)
    mock_calc.calculate_order_price.assert_called_once_with(mock_order)
    mock_order.print_order.assert_called_once()
    mock_print_invalid.assert_not_called() 

  @patch('order_manager.read_input')
  @patch('order_manager.is_valid')
  @patch('order_manager.PriceCalculator')
  @patch('order_manager.print_invalid_order')
  def test_process_orders_invalid_data(self, mock_print_invalid, mock_calc_cls, mock_is_valid, mock_read_input):
    mock_read_input.return_value = ['blogi_duomenys']
    mock_is_valid.return_value = False
    mock_calc = MagicMock()
    mock_calc_cls.return_value = mock_calc
    manager = OrderManager()
    manager.process_orders_from_file('fake_path.txt')

    mock_print_invalid.assert_called_once_with('blogi_duomenys')
    mock_calc.update_monthly_state.assert_not_called()
