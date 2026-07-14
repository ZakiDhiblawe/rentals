import frappe

def execute():
    vehicle = frappe.db.get_all(
        "Vehicle",
    )

    for v in vehicle:
        vehicle = frappe.get_doc("Vehicle", v)
        vehicle.set_title()  # Call the set_title method to update the title
        vehicle.save()  # Save the updated document

    frappe.db.commit()  # Commit the changes to the database