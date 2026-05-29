from order import Order
from shipping_rates import SHIPPING_RATES


class PriceCalculator:
  """Calculates shipping transaction prices by enforcing specific discount rules."""
  def __init__(self):
    self.lp_l_count = None
    self.month = None
    self.discount_balance = None
    
    self.rules = [
        self._rule_lowest_s_price,
        self._rule_third_lp_l_free
    ]

  def calculate_order_price(self, order: Order) -> Order:
    """
      Applies pricing rules to calculate an order's final price and discount.

      Iterates sequentially through the registered `rules`. Once a rule yields 
      a discount greater than zero, it is capped against the remaining monthly 
      `discount_balance`, applied to the order, and the evaluation cycle ends.

      Args:
        order (Order): The Order instance requiring price calculation.

      Returns:
        Order: The mutated Order instance containing updated `reduced_price` 
               and `discount` attributes.
    """
    discount = 0
    for rule in self.rules:
        potential_discount = rule(order)
        if potential_discount > 0:
            discount = min(potential_discount, self.discount_balance)
            break
    order.reduced_price = order.base_price - discount
    order.discount = discount
    self._update_discount_balance(order.discount)
    return order
  
  def _rule_lowest_s_price(self, order: Order) -> float:
    """
      Discount Rule: Matches Small (S) packages against the lowest market rate.

      Args:
          order (Order): The Order instance being evaluated.

      Returns:
          float: Potential discount amount. Returns 0 if package is not Small.
    """
    if order.size == 'S':
      smallest_s = min(prov['S'] for prov in SHIPPING_RATES.values())
      return (order.base_price - smallest_s)
    return 0
  
  def _rule_third_lp_l_free(self, order: Order) -> float:
    """
      Discount Rule: Every third Large (L) LP shipment is entirely free.

      Args:
          order (Order): The Order instance being evaluated.

      Returns:
          float: Potential discount amount equal to base price on the 3rd match, 
              otherwise 0.
    """
    if order.size == 'L' and order.carrier == 'LP':
      self.lp_l_count += 1
      if self.lp_l_count == 3:
        return order.base_price
    return 0

  def _update_discount_balance(self, discount: float) -> None:
    """
      Deducts a given discount from the current month's remaining balance pool.

      Ensures that the internal state tracking never drops below a baseline of 0.

      Args:
          discount (float): The actual discount value subtracted from the pool.
      Returns:
          None: This method mutates internal state without returning a value.
    """   
    self.discount_balance -= discount
    if self.discount_balance < 0:
      self.discount_balance = 0
  
  def update_monthly_state(self, order: Order) -> None:
    """
      Resets monthly tracking state when a new month is detected in the order stream.
      This method should be invoked for each order before price calculation to 
      ensure that monthly limits and counters are correctly maintained.

      Args:
          order (Order): The Order instance being evaluated for month change.
      Returns:
          None: This method mutates internal state without returning a value.
    """
    new_month = order.date[:7]
    if self.month != new_month:
      self.month = new_month
      self.discount_balance = 10.00
      self.lp_l_count = 0
