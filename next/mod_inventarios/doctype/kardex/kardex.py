# -*- coding: utf-8 -*-
# Copyright (c) 2019, orlando and contributors
# For license information, please see license.txt

from __future__ import unicode_literals
import frappe
from frappe.model.document import Document

class Kardex(Document):
	def on_update(self):
		if self.docstatus == 1:
			producto = frappe.get_doc("Productos",self.producto)         
			proalmacen =     frappe.db.exists("producto_almacen", {"parent":producto.name, "almacen": self.almacen  })
			if not proalmacen :
				producto.append("producto_almacen", {"almacen":self.almacen,"cantidad":self.cantidad})
				
			else:
				proalmacen.cantidad = proalmacen.cantidad + self.cantidad
				
			producto.save()       
