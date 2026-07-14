# Copyright (c) 2026, zaki dhiblaawe and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.query_builder.functions import Count, Sum


def execute(filters: dict | None = None):
	"""Return report columns and grouped ride-booking data."""

	columns = get_columns()
	data = get_data(filters)
	chart = get_chart(data)


	return columns, data, "massage summary", chart


def get_columns() -> list[dict]:
	"""Define the four report columns."""

	return [
		{
			"label": _("Make"),
			"fieldname": "make",
			"fieldtype": "Data",
			"width": 200,
		},
		{
			"label": _("Total Amount"),
			"fieldname": "total_amount",
			"fieldtype": "Currency",
			"width": 160,
		},
		{
			"label": _("Vehicles"),
			"fieldname": "vehicles",
			"fieldtype": "Int",
			"width": 120,
		},
		{
			"label": _("Rides"),
			"fieldname": "rides",
			"fieldtype": "Int",
			"width": 100,
		},
	]


def get_data(filters: dict | None = None) -> list[dict]:
	"""
	Return one row for each vehicle make.

	vehicles = unique number of cars
	rides = total number of Ride Booking records
	"""

	RideBooking = frappe.qb.DocType("Ride Booking")
	Vehicle = frappe.qb.DocType("Vehicle")

	query = (
		frappe.qb.from_(RideBooking)
		.left_join(Vehicle)
		.on(RideBooking.vehicle == Vehicle.name)
		.select(
			Vehicle.make.as_("make"),
			Sum(RideBooking.total_amount).as_("total_amount"),
			Count(RideBooking.vehicle).distinct().as_("vehicles"),
			Count(RideBooking.name).as_("rides"),
		)
		.where(RideBooking.docstatus.isin([0, 1]))
		.groupby(Vehicle.make)
		.orderby(Vehicle.make)
	)

	return query.run(as_dict=True)


def get_chart(data: list[dict]) -> dict:
	"""Return chart data grouped by vehicle make."""

	return {
		"data": {
			"labels": [
				row.get("make") or _("Unknown")
				for row in data
			],
			"datasets": [
				{
					"name": _("Total Amount"),
					"values": [
						row.get("total_amount") or 0
						for row in data
					],
				},
				{
					"name": _("Vehicles"),
					"values": [
						row.get("vehicles") or 0
						for row in data
					],
				},
				{
					"name": _("Rides"),
					"values": [
						row.get("rides") or 0
						for row in data
					],
				},
			],
		},
		"type": "line",
		"height": 300,
	}