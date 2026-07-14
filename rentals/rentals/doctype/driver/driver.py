# Copyright (c) 2026, zaki dhiblaawe and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Driver(Document):
	def before_save(self):
		# Add any custom logic you want to execute before saving the document
		self.set_full_name()

	def set_full_name(self):
		# Concatenate first name and last name to create full name
		self.full_name = f"{self.first_name} {self.last_name} - ID: {self.name}"
