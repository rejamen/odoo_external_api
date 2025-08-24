# Odoo External API

This repository is part of my work in **aidooit**, the space I have created to learn by doing, create and share. 

You can see the video related to this specific repo here https://youtu.be/eg2EwjYtXwU and more content on my [YouTube channel](https://www.youtube.com/@aidooit/videos) 

If you like it, and want to support my work, please consider subscribing to my channel and sharing the content with others who might find it useful. 

You can also [buy me a coffee](https://buymeacoffee.com/rejamen) ☕ 🙏

## Repository Overview

This repository contains Python script for interacting with Odoo using both XML-RPC and JSON-RPC protocols. It provides functionality to perform various operations on Odoo records and includes performance benchmarking capabilities.

## Features

- **XML-RPC Integration**: Connect to Odoo using XML-RPC protocol
- **JSON-RPC Integration**: Connect to Odoo using JSON-RPC protocol
- **Company Management**: Retrieve company information from Odoo
- **Sale Order Operations**: Confirm and delete sale orders
- **Performance Benchmarking**: Compare performance between XML-RPC and JSON-RPC methods

## Prerequisites

- Python 3.6 or higher
- Access to an Odoo instance
- Valid Odoo user credentials with appropriate permissions

## Setup Instructions

### 1. Create Virtual Environment

```bash
# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install requests
```

Note: `xmlrpc.client` is part of Python's standard library, so no additional installation is required.

### 3. Configuration

Before running the scripts, you need to configure the connection parameters in `main.py`:

```python
# Database configuration
db = 'your_database_name'           # Your Odoo database name
url = 'http://your-odoo-server'     # Your Odoo server URL (e.g., http://localhost:8069)
username = 'your_username'          # Your Odoo username
password = 'your_password'          # Your Odoo password
```

**Security Note**: For production use, consider using environment variables or a configuration file to store sensitive credentials instead of hardcoding them.

## Available Functions

### Company Operations
- `get_companies_xmlrpc()`: Retrieve all companies using XML-RPC
- `get_companies_jsonrpc()`: Retrieve all companies using JSON-RPC

### Sale Order Operations
- `confirm_sale_order_xmlrpc(order_id)`: Confirm a sale order using XML-RPC
- `confirm_sale_order_jsonrpc(order_id)`: Confirm a sale order using JSON-RPC
- `delete_sale_order_xmlrpc(order_id)`: Delete a sale order using XML-RPC
- `delete_sale_order_jsonrpc(order_id)`: Delete a sale order using JSON-RPC

### Utility Functions
- `benchmark(func, n=100)`: Performance benchmark any function
- `auth_jsonrpc()`: Authenticate and get user ID for JSON-RPC calls
- `json_rpc(url, method, params)`: Generic JSON-RPC call handler

## Usage Examples

### Basic Usage

```python
# Get companies using XML-RPC
companies = get_companies_xmlrpc()
print("Companies:", companies)

# Get companies using JSON-RPC
companies_json = get_companies_jsonrpc()
print("Companies (JSON-RPC):", companies_json)
```

### Performance Benchmarking

```python
# Compare performance between XML-RPC and JSON-RPC
print("Benchmarking XML-RPC:")
benchmark(get_companies_xmlrpc, n=10)

print("Benchmarking JSON-RPC:")
benchmark(get_companies_jsonrpc, n=10)
```

### Sale Order Operations

```python
# Confirm a sale order
order_id = 123  # Replace with actual order ID
confirm_sale_order_xmlrpc(order_id)

# Delete a sale order
delete_sale_order_xmlrpc(order_id)
```

## Running the Script

```bash
# Ensure your virtual environment is activated
python main.py
```

## Project Structure

```
odoo_external_api/
├── main.py          # Main script with all functionality
├── README.md        # This documentation file
└── venv/           # Virtual environment (after setup)
```

## Error Handling

The scripts include basic error handling:
- HTTP errors are raised for failed requests
- Authentication failures will be visible in the response
- Invalid order IDs or insufficient permissions will return appropriate error messages

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is provided as-is for educational and development purposes.

## Support

For issues related to Odoo configuration or API usage, please refer to the official Odoo documentation or community forums.


