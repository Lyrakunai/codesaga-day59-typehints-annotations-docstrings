#========================================================================
# Day59   PRACTICE
# Product Pricing API
#=========================================================================

def calculate_product_price(
    original_price: float,
    quantity: int,
    discount_percentage: float
) -> float:
    
    """
    Calculate the final payable price after applying discount.

    Args:
        original_price (float): Original price of one product.
        quantity (int): Number of purchased products.
        discount_percentage (float): Discount percentage.

    Returns:
        float: Final payable amount after discount.
    """
    total_price = original_price * quantity
    discount_amount = total_price * discount_percentage / 100
    payable_price = total_price - discount_amount

    return payable_price


toy_car = calculate_product_price(799.49, 2, 10)

print(f"You need to pay: {toy_car}")
print(calculate_product_price.__annotations__)
print(calculate_product_price.__doc__)