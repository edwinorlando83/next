# Copyright (c) 2022, Ing. Orlando Cholota and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document
from next.utilidades.utils import *
class bom_orden(Document):
	def on_update(self):
		if self.docstatus == 1:
			for item in self.bom_orden_detalle:
				insert_kardex( "PRODUCCIÓN", self.ordp_almacen,item.bodp_producto,item.bodp_precio, item.bodp_cantidad,item.name )
