#======================================================================================
# Day 59 - MINI CHALLENGE
# Smart Customer Data Quality Analyzer
#======================================================================================

def customer_data_quality_analyzer(customer_datas: list[dict]) -> dict[str, int]:
    """
    Analyzes customer records and counts valid, invalid, and total records.

    Args:
        customer_datas (list[dict]): A list of customer dictionaries containing
        'name', 'age', and 'purchase_amount'.

    Validity Rules:
        - Each record must be a dictionary.
        - 'name' must be a non-empty string with only alphabets.
        - 'age' must be an integer greater than or equal to 18.
        - 'purchase_amount' must be an integer or float greater than 0.

    Returns:
        dict[str, int]: A dictionary with valid, invalid, and total record counts.
        An empty list returns zero for all three counts.
    """
    valid_record = 0
    invalid_record = 0

    for customer in customer_datas:
        if not isinstance(customer, dict):
            invalid_record += 1
            continue

        name = customer.get("name")
        age = customer.get("age")
        amount = customer.get("purchase_amount")

        is_name_valid = (
            isinstance(name, str)
            and len(name.strip()) > 0
            and name.replace(" ", "").isalpha()
        )

        is_age_valid = type(age) is int and age >= 18

        is_amount_valid = (
            type(amount) in (int, float)
            and amount > 0
        )

        if is_name_valid and is_age_valid and is_amount_valid:
            valid_record += 1
        else:
            invalid_record += 1

    result =    {
        "valid records": valid_record,
        "invalid records": invalid_record,
        "total records": len(customer_datas)
        }

    return result

# Function Annotations Inspector
def inspect_function_annotations(func) -> dict:
    """Retrieves the attached type hints (annotations) of a given function."""
    return func.__annotations__


# ==============================
# TESTING - CUSTOMER DATA ANALYZER
# ==============================

# Test 1: Normal valid and invalid records
customers = [
    {
        "name": "Rahul Sharma",
        "age": 25,
        "purchase_amount": 1500.50
    },
    {
        "name": "Priya Singh",
        "age": 22,
        "purchase_amount": 800
    },
    {
        "name": "",
        "age": 24,
        "purchase_amount": 500
    },
    {
        "name": "Aman Kumar",
        "age": "20",
        "purchase_amount": 700
    },
    {
        "name": "Neha Verma",
        "age": 28,
        "purchase_amount": -100
    }
]

print("Test 1: Normal Records")
print(customer_data_quality_analyzer(customers))


# Test 2: Empty collection
print("\nTest 2: Empty Collection")
print(customer_data_quality_analyzer([]))


# Test 3: Missing required information
missing_info = [
    {"name": "Ravi Kumar", "purchase_amount": 500},
    {"name": "Anjali", "age": 23},
    {"age": 25, "purchase_amount": 300}
]

print("\nTest 3: Missing Information")
print(customer_data_quality_analyzer(missing_info))


# Test 4: Invalid record types
invalid_records = [
    "Not a dictionary",
    100,
    None,
    ["Rahul", 25, 500]
]

print("\nTest 4: Invalid Record Types")
print(customer_data_quality_analyzer(invalid_records))


# Test 5: Boolean values should not pass numeric validation
boolean_records = [
    {
        "name": "Rohan",
        "age": True,
        "purchase_amount": 500
    },
    {
        "name": "Simran",
        "age": 22,
        "purchase_amount": True
    }
]

print("\nTest 5: Boolean Edge Cases")
print(customer_data_quality_analyzer(boolean_records))


# Test 6: Function annotations inspection
print("\nTest 6: Function Annotations")
print(inspect_function_annotations(customer_data_quality_analyzer))