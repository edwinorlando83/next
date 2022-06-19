# -*- coding: utf-8 -*-
# Copyright (c) 2019, orlando and contributors
# For license information, please see license.txt

from __future__ import unicode_literals
import frappe
from frappe.model.document import Document
from next.utilidades.utils import *

class RegistrodePagos(Document):
	def before_insert(self):
		setEmisor(self)
	def getdatosFacturaGastos(self,name):
		factura=frappe.get_doc('Factura Compras Gastos',name)
		return factura

	def getdatosFacturaInventarios(self,name):
		factura=frappe.get_doc('Factura Compras',name)
		return factura

@frappe.whitelist()
def getFacturasGastoPendientesdePago(doctype, txt, searchfield, start, page_len, filters):
	proveedores= filters.get('proveedores')
	sql = " select   name, CONCAT('Total:',format(importetotal,2),'   Saldo:',format(saldo,2)) AS resumen   FROM  `tabFactura Compras Gastos` where  proveedor ='{0}'   and saldo <> 0 ".format(proveedores)
	return frappe.db.sql(sql)

@frappe.whitelist()
def getFacturasPendientesdePago(doctype, txt, searchfield, start, page_len, filters):
	proveedores= filters.get('proveedores')
	sql = " select   name, CONCAT('Total:',format(importetotal,2),'   Saldo:',format(saldo,2)) AS resumen   FROM  `tabFactura de Compras` where  proveedor ='{0}'   and saldo <> 0 ".format(proveedores)
	return frappe.db.sql(sql)
