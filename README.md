# Speedy Eats Restaurant Billing Application

A Streamlit-based web application for restaurant billing with automatic GST calculation.

## Features

- Multi-page navigation (Order Entry and Receipt)
- Customer name input
- Menu display with prices
- Quantity selection for each menu item
- Automatic calculations:
  - Subtotal (sum of all items)
  - GST (5% tax)
  - Final total
- Professional receipt generation

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

Run the Streamlit app:
```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

## Usage

1. **Order Entry Page:**
   - Enter the customer's name
   - Select quantities for menu items
   - View the order summary with calculations

2. **Receipt Page:**
   - View the complete billing receipt
   - See all ordered items with line totals
   - View subtotal, GST, and final total

## Menu Configuration

Menu items and prices can be customized in `menu_config.py`
