# Copyright (c) 2023, Ing. Orlando Cholota and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document

class plandecuentas(Document):
	def validate(self):
		self.nombre = self.cuenta + ' ' + self.descripcion 
