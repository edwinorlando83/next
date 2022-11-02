# Copyright (c) 2022, Ing. Orlando Cholota and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document

class atributo_productos(Document):
	def validate(self):
		str = ""
		for rw in self.atributo_valor:
			str += rw.atri_valor + ","
		self.atpr_atributos = str[:-1]
			
