## Shipping Order Price Calculator

This project processes shipping orders from an input file, applies pricing rules and discounts, and outputs the calculated prices for each order. It is designed to handle monthly discount limits and special offers for specific carriers and package sizes.

### Features
- Reads orders from a text file (default: `input.txt`)
- Calculates shipping prices based on carrier and package size
- Applies monthly discount rules:
	- Up to 10 EUR discount per month
	- S-sized packages always at the lowest available S price
	- Every 3rd L-sized package shipped by LP in a month is free
- Invalid orders are marked as 'Ignored' in the output.

### Project Structure

```
experimentation_task/
├── main.py                # Entry point for running the program
├── order_manager.py       # Handles order processing and validation
├── order.py               # Order data structure and printing
├── price_calculator.py    # Pricing and discount logic
├── shipping_rates.py      # Shipping rates for carriers and sizes
├── utils.py               # Utility functions (input reading, validation)
├── input.txt              # Example input file
├── expected_output.txt    # Example expected output
├── test/                  # Unit tests and test input files
└── README.md              # Project documentation
```

### Usage

1. Place your orders in `input.txt`, one per line, in the format:
	 ```
	 YYYY-MM-DD SIZE CARRIER
	 ```
	 Example:
	 ```
	 2015-02-01 S MR
	 2015-02-03 L LP
	 ```
2. Create and activate pip environment
	 ```sh
	 python3 -m venv .venv
	 ```
   Activate in Linux/Mac:
	 ```sh
	 source .venv/bin/activate
	 ```
  Activate in Windows:
	 ```sh
	 .venv\Scripts\Activate.ps1
	 ```

2. Run the program:
	 ```sh
	 python main.py [input_file]
	 ```
	 If no input file is specified, `input.txt` is used by default.

3. The output will be printed to the console, showing the calculated price and discount for each order.


### Testing

Unit tests are located in the `test/` directory. To run tests:

```
python3 -m unittest discover test
```
