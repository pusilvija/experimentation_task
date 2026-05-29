import sys
from order_manager import OrderManager


def main():
    input_file = sys.argv[1] if len(sys.argv) > 1 else 'input.txt'
    manager = OrderManager()
    manager.process_orders_from_file(input_file)

if __name__ == '__main__':
    main()
