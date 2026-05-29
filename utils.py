from shipping_rates import SHIPPING_RATES


def read_input(file_path: str = None):
  """
  Reads and tokenizes text data line-by-line from a specified file.

  Args:
      file_path (str, optional): The path to the input text file. If None,
                                  a default path defined within the function will be used.
  Yields:
      list: A list of strings representing the tokenized components of each line (date, size, carrier).
  """
  try:
    with open(file_path, 'r') as file:
      for line in file:
        line = line.strip().split()
        yield line
  except FileNotFoundError:
      print(f"Error: The file '{file_path}' could not be found.")


def is_valid(order_data: list) -> bool:
  """
  Validates the structure and content of a single order data line.

  In order to keep code simple kept in one function, but in a more complex system, this could be broken down into multiple validation functions (e.g., validate_date, validate_size, validate_carrier).

  Args:
      order_data (list): A list containing the date, size, and carrier information.

  Returns:
      bool: True if the order data is valid, False otherwise.
  """
  if len(order_data) != 3:
    return False
  date, size, carrier = order_data
  if carrier not in SHIPPING_RATES:
    return False
  if size not in SHIPPING_RATES[carrier]:
    return False
  if len(date) != 10 or date[4] != '-' or date[7] != '-':
    return False
  return True


def print_invalid_order(order: list):
  """  Prints an invalid order in the specified format."""
  print(' '.join(order), 'Ignored')
