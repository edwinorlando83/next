# Copyright (c) 2022, Ing. Orlando Cholota and contributors
# For license information, please see license.txt

import frappe
import json
from frappe.model.document import Document

class app_parametros_admin(Document):
	
	@frappe.whitelist()
	def export_tra(self):
		lst = frappe.get_all("Translation",fields=["source_text","translated_text"])

		with open("/home/frappe/frappe-bench/apps/next/datatraduccion.json", "w") as outfile:
			json.dump(lst, outfile)
		return "Exportado Correctamnete"