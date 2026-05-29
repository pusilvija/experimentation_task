from shipping_rates import SHIPPING_RATES


class Order:
  """
  Represents an individual shipment transaction.

  This data structure holds the raw properties of an order and dynamically
  looks up its standard pricing. It also tracks the state of applied financial 
  adjustments (discounts) calculated during processing.
  """
  def __init__(self, order_data: list):
    self.date = order_data[0]
    self.size = order_data[1]
    self.carrier = order_data[2]
    self.base_price = SHIPPING_RATES[self.carrier][self.size]

    self.discount = None
    self.reduced_price = None

  def print_order(self):
    discount = '-' if self.discount == 0 else f'{self.discount:.2f}'
    reduced_price = f'{self.reduced_price:.2f}'

    print(self.date, self.size, self.carrier, reduced_price, discount)
