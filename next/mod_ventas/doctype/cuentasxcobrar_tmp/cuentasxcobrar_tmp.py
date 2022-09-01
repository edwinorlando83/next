# Copyright (c) 2022, Ing. Orlando Cholota and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class cuentasxcobrar_tmp(Document):
	
	def sincronizar(self):    		
		lstcc = frappe.get_all('cuentasxcobrar_tmp',fields=["name","fecha","numero_doc","tipo_doc","cliente","valor","observaciones"] )
		for item in lstcc:
			

                     