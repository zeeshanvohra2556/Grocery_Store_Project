# Grocery Store Project

![Python](https://img.shields.io/badge/Python-3-blue?logo=python&logoColor=white)
![Interface](https://img.shields.io/badge/Interface-Command%20Line-darkgreen)

A lightweight Python command-line application for selecting products, building a shopping cart, and calculating a tax-inclusive final bill.

## Overview

Grocery Store Project provides an interactive menu for three product categories:

| Category | Available Items |
| --- | --- |
| Vegetables | Lady Finger, Spinach, Eggplant, Cabbage |
| Fruits | Mango, Apple, Banana, Cherry |
| Stationery | Pencil, Eraser, Sharpener, Scale |

The application collects item quantities, maintains a running cart, calculates the gross amount, and applies a user-defined tax percentage before displaying the net amount.

## Key Features

- Simple menu-based navigation
- Three organized product categories
- Letter-code item selection
- Quantity-based price calculation
- Running cart display
- Configurable tax calculation
- Clear gross, tax, and net totals
- Beginner-friendly Python implementation

## Application Preview

### Shopping and Cart

Select product categories and quantities to add items to the cart.

![Shopping and cart workflow](screenshots/grocery-store-cart.png)

### Checkout and Billing

Exit the store, review purchased items, enter a tax percentage, and calculate the final amount.

![Checkout and billing workflow](screenshots/grocery-store-bill.png)

## Project Structure

```text
Grocery_Store/
├── Grocery_Store.py
├── README.md
└── screenshots/
    ├── grocery-store-cart.png
    └── grocery-store-bill.png
```

## Getting Started

### Prerequisites

- Python 3.8 or later

No external Python packages are required.

### Installation

Clone the repository:

```bash
git clone https://github.com/zeeshanvohra2556/Grocery_Store_Project.git
cd Grocery_Store_Project
```

### Run the Application

```bash
python Grocery_Store.py
```

## Usage

1. Choose `1`, `2`, or `3` to open a product category.
2. Choose an item using its letter code.
3. Enter the required quantity.
4. Repeat the process or choose `4` to checkout.
5. Enter the tax percentage to view the final payable amount.

## Billing Example

| Entry | Amount |
| --- | ---: |
| Lady Finger: 3 units | $150 |
| Banana: 4 units | $160 |
| Gross Amount | $310 |
| Tax: 10% | $31 |
| **Net Amount** | **$341** |

## Technologies

- Python
- Standard input/output
- Python dictionaries and lists
- Arithmetic and built-in collection operations

## Author

**Zeeshan Vohra**

- GitHub: [@zeeshanvohra2556](https://github.com/zeeshanvohra2556)
