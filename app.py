import streamlit as st
from menu_config import MENU_ITEMS, GST_RATE, CURRENCY_SYMBOL

# Page configuration
st.set_page_config(
    page_title="Restaurant Billing",
    page_icon="🍔",
    layout="wide"
)

# Initialize session state
def initialize_session_state():
    """Initialize session state variables for customer name and quantities"""
    if 'customer_name' not in st.session_state:
        st.session_state.customer_name = ""
    
    if 'quantities' not in st.session_state:
        st.session_state.quantities = {item: 0 for item in MENU_ITEMS.keys()}

# Calculation functions
def calculate_subtotal(quantities):
    """Calculate subtotal by summing (price × quantity) for all items"""
    subtotal = sum(MENU_ITEMS[item] * qty for item, qty in quantities.items())
    return round(subtotal, 2)

def calculate_gst(subtotal):
    """Calculate GST as 5% of subtotal, rounded to nearest paisa"""
    gst = subtotal * GST_RATE
    return round(gst, 2)

def calculate_final_total(subtotal, gst):
    """Calculate final total as subtotal + GST"""
    return round(subtotal + gst, 2)

# Page navigation
def main():
    initialize_session_state()
    
    # Initialize current page in session state
    if 'current_page' not in st.session_state:
        st.session_state.current_page = 1
    
    # Display the appropriate page
    if st.session_state.current_page == 1:
        show_customer_name_page()
    elif st.session_state.current_page == 2:
        show_menu_page()
    else:
        show_receipt_page()

def show_customer_name_page():
    """Page 1: Customer name entry"""
    st.title("🍔 Speedy Eats Restaurant")
    st.header("Welcome!")
    
    st.write("Please enter your name to begin your order:")
    
    customer_name = st.text_input(
        "Customer Name",
        value=st.session_state.customer_name,
        placeholder="Enter your name",
        key="customer_name_input"
    )
    st.session_state.customer_name = customer_name
    
    st.write("")
    st.write("")
    
    if st.button("Next →", type="primary", use_container_width=True):
        if customer_name.strip():
            st.session_state.current_page = 2
            st.rerun()
        else:
            st.warning("Please enter your name to continue")

def show_menu_page():
    """Page 2: Menu display and quantity selection"""
    st.title("🍔 Speedy Eats Restaurant")
    st.header(f"Hello, {st.session_state.customer_name}!")
    
    st.subheader("Our Menu")
    st.write("Select quantities for the items you'd like to order:")
    
    # Display menu in a table format with quantity selectors
    col1, col2, col3 = st.columns([3, 2, 2])
    
    with col1:
        st.write("**Item**")
    with col2:
        st.write("**Price**")
    with col3:
        st.write("**Quantity**")
    
    st.divider()
    
    for item, price in MENU_ITEMS.items():
        col1, col2, col3 = st.columns([3, 2, 2])
        
        with col1:
            st.write(f"{item}")
        with col2:
            st.write(f"{CURRENCY_SYMBOL}{price:.2f}")
        with col3:
            quantity = st.number_input(
                f"Qty for {item}",
                min_value=0,
                value=st.session_state.quantities[item],
                step=1,
                key=f"qty_{item}",
                label_visibility="collapsed"
            )
            st.session_state.quantities[item] = quantity
    
    st.divider()
    
    # Show live billing preview
    st.subheader("Current Order Total")
    
    subtotal = calculate_subtotal(st.session_state.quantities)
    gst = calculate_gst(subtotal)
    final_total = calculate_final_total(subtotal, gst)
    
    col1, col2 = st.columns([2, 1])
    with col1:
        st.write("**Subtotal:**")
        st.write("**GST (5%):**")
        st.write("**Final Total:**")
    with col2:
        st.write(f"{CURRENCY_SYMBOL}{subtotal:.2f}")
        st.write(f"{CURRENCY_SYMBOL}{gst:.2f}")
        st.write(f"**{CURRENCY_SYMBOL}{final_total:.2f}**")
    
    st.divider()
    
    # Navigation buttons
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Back", use_container_width=True):
            st.session_state.current_page = 1
            st.rerun()
    with col2:
        if st.button("Generate Bill →", type="primary", use_container_width=True):
            # Check if any items are selected
            if any(qty > 0 for qty in st.session_state.quantities.values()):
                st.session_state.current_page = 3
                st.rerun()
            else:
                st.warning("Please select at least one item to generate the bill")

def show_receipt_page():
    """Page 3: Display the final bill/receipt"""
    st.title("🍔 Speedy Eats Restaurant")
    st.header("Your Bill")
    
    # Display customer name
    st.subheader(f"Customer: {st.session_state.customer_name}")
    
    st.divider()
    
    # Display ordered items
    st.write("**Order Details:**")
    st.write("")
    
    # Table header
    col1, col2, col3, col4 = st.columns([3, 1, 2, 2])
    with col1:
        st.write("**Item**")
    with col2:
        st.write("**Qty**")
    with col3:
        st.write("**Price**")
    with col4:
        st.write("**Total**")
    
    st.divider()
    
    # Display items with non-zero quantities
    for item, qty in st.session_state.quantities.items():
        if qty > 0:
            price = MENU_ITEMS[item]
            line_total = price * qty
            
            col1, col2, col3, col4 = st.columns([3, 1, 2, 2])
            with col1:
                st.write(item)
            with col2:
                st.write(qty)
            with col3:
                st.write(f"{CURRENCY_SYMBOL}{price:.2f}")
            with col4:
                st.write(f"{CURRENCY_SYMBOL}{line_total:.2f}")
    
    st.divider()
    
    # Calculate and display totals
    subtotal = calculate_subtotal(st.session_state.quantities)
    gst = calculate_gst(subtotal)
    final_total = calculate_final_total(subtotal, gst)
    
    col1, col2 = st.columns([3, 2])
    with col1:
        st.write("")
    with col2:
        st.write(f"**Subtotal:** {CURRENCY_SYMBOL}{subtotal:.2f}")
        st.write(f"**GST (5%):** {CURRENCY_SYMBOL}{gst:.2f}")
        st.write("")
        st.write(f"### **Final Total: {CURRENCY_SYMBOL}{final_total:.2f}**")
    
    st.divider()
    st.success("✅ Thank you for dining at Speedy Eats!")
    
    st.write("")
    
    # Navigation buttons
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Back to Menu", use_container_width=True):
            st.session_state.current_page = 2
            st.rerun()
    with col2:
        if st.button("New Order", type="primary", use_container_width=True):
            # Reset everything for a new order
            st.session_state.customer_name = ""
            st.session_state.quantities = {item: 0 for item in MENU_ITEMS.keys()}
            st.session_state.current_page = 1
            st.rerun()
    subtotal = calculate_subtotal(st.session_state.quantities)
    gst = calculate_gst(subtotal)
    final_total = calculate_final_total(subtotal, gst)
    
    col1, col2 = st.columns([4, 2])
    with col1:
        st.write("")
    with col2:
        st.write(f"**Subtotal:** ${subtotal:.2f}")
        st.write(f"**GST (5%):** ${gst:.2f}")
        st.write(f"**Final Total:** ${final_total:.2f}")
    
    st.divider()
    st.success("✅ Thank you for dining at Speedy Eats!")

if __name__ == "__main__":
    main()
