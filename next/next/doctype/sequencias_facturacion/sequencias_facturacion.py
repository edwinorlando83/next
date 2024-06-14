# Copyright (c) 2024, Ing. Orlando Cholota and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class sequencias_facturacion(Document):
	def validate(self): 
		self.pk = self.tipo_documento +"-" +   self.establecimiento +"-" + self.punto_emision+"-" + self.secuencia

