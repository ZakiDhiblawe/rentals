import frappe

@frappe.whitelist()
def get_drivers():
    """
    Get a list of drivers from the database.
    """
    drivers = frappe.get_all('Driver', fields=['name', 'full_name', 'license_number'])
    return drivers


def get_available_vehicles():
    print("function is executed")