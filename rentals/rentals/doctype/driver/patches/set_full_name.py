import frappe

def execute():
    # Get all Driver records
    drivers = frappe.get_all("Driver", fields=["name", "first_name", "last_name"])

    for driver in drivers:
        # Fetch the full document to access all fields
        driver_doc = frappe.get_doc("Driver", driver.name)
        # Update the full_name field
        driver_doc.set_full_name()
        # Save the document to persist changes
        driver_doc.save()