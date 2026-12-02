#========================================================================
# Day59   PRACTICE
# Customer Registration System
#=========================================================================

def customer_registration_system(
    full_name: str,
    age: int,
    email_address: str
) -> bool:
    """
    Check customer registration eligibility based on age.

    Args:
        full_name (str): Customer's full name.
        age (int): Customer's current age.
        email_address (str): Customer's email address.

    Returns:
        bool: True if the customer meets the age requirement,
        otherwise False.
    """
    status = False
    registration_status = "Registration failed"

    if age >= 18:
        status = True
        registration_status = "Registration successful"

    customer_details = {
        "full name": full_name,
        "age": age,
        "email address": email_address,
        "registration status": registration_status
    }

    print(customer_details)
    return status


check_registrations = customer_registration_system(
    "Naina", 26, "naina123@gmail.com"
)

annotations = customer_registration_system.__annotations__
docstrings = customer_registration_system.__doc__

print(check_registrations)
print(annotations)
print(docstrings)