# Copyright (c) 2026, zaki dhiblaawe and contributors
# For license information, please see license.txt

# import frappe
from frappe.website.website_generator import WebsiteGenerator


class Vehicle(WebsiteGenerator):
	def before_save(self):
		
		self.set_title()  # Call the set_title method before saving the document

	def set_title(self):
		# Set the title of the document based on the vehicle's make and model
		self.title = f"{self.make} {self.model} - {self.year} - {self.name}"
