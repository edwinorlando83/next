# Copyright (c) 2022, Ing. Orlando Cholota and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document

class cheque_postfechado(Document):
	def validate(self):
		self.saldo = self.total
