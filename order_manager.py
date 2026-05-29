from order import Order
from price_calculator import PriceCalculator
from utils import print_invalid_order, read_input, is_valid


class OrderManager:
  """
  Manages the end-to-end order processing lifecycle from a data source.

  This class acts as an orchestrator that coordinates data ingestion, 
  validation, business logic application (pricing/discounts), and output generation.
  """
  def process_orders_from_file(self, input_path: str = None) -> None:
    """
    Reads orders from a file, calculates their final pricing, and outputs the results.
    Args:
      input_path (str, optional): The file path to the text file containing 
      the order logs. 
      If None, a default file path defined within `read_input` will be used.

    Returns:
      None: This method processes data in-place and outputs directly to 
            stdout without returning a value.
    """
    price_calculator = PriceCalculator()
    for order_data in read_input(input_path):
      if is_valid(order_data):
        order = Order(order_data) 
        price_calculator.update_monthly_state(order)
        order = price_calculator.calculate_order_price(order)
        order.print_order()
      else:
        print_invalid_order(order_data)
