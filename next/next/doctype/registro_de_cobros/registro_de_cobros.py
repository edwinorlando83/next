from __future__ import unicode_literals
import frappe
from frappe.model.document import Document

class RegistrodeCobros(Document):
	def validate (self):
		suma = 0
		for row in self.detalle_pagos:
			suma = suma + row.cantidad

		self.totalcobro = suma
    		
	def on_update(doc):
		if doc.docstatus == 1:
			if doc.tipo == "FACTURA": 			
				updateSaldoFactura(doc)

	@frappe.whitelist()
	def getdatosFactura(self,name):
		factura=frappe.get_doc('Factura en Ventas',name)
		return factura

@frappe.whitelist()
def getdatosFactura(name):
	factura= frappe.get_doc('Factura en Ventas',name)	 
	return factura

@frappe.whitelist()
def getFacturasPendientesdePago(doctype, txt, searchfield, start, page_len, filters):
	cliente= filters.get('cliente')
	sql = "select   name, CONCAT('Total:',format(importetotal,2),'   Saldo:',format(saldo,2)) AS resumen  from  `tabFactura en Ventas` where cliente ='{0}' and docstatus =1 and saldo <> 0 ".format(cliente)
	return frappe.db.sql(sql)

def updateSaldoFactura(doc):   
        sqlup="UPDATE  `tabFactura en Ventas` T1  INNER JOIN   `tabdetallepago_fac_ventas` T2    ON T1.name = T2.factura SET T1.saldo= T1.saldo - T2.cantidad WHERE T2.parent =   '"+doc.name+"' "
        frappe.db.sql(sqlup)


 

