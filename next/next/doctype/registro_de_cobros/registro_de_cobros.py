from __future__ import unicode_literals
import frappe
from frappe.model.document import Document

class RegistrodeCobros(Document):
	def on_update(doc):
		totalcobro = getTotalCobro(doc.name)
		doc.totalcobro = totalcobro
		frappe.db.set_value("Registro de Cobros", doc.name, "totalcobro", totalcobro)
		if doc.docstatus == 1:
			if   getNumeroFacturas(doc.name) == 0  :
				frappe.throw("Para validar, debe agregar por lo menos una factura")
			else:
				updateSaldoFactura(doc)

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
	sql = "select   name, CONCAT('Total:',format(importetotal,2),'   Saldo:',format(saldo,2)) AS resumen  from  `tabFactura en Ventas` where cliente ='{0}' and estado ='AUTORIZADO' and saldo <> 0 ".format(cliente)
	return frappe.db.sql(sql)

def getTotalCobro(namecobro):
    obj_select = frappe.db.sql(""" select  sum(cantidad) from  `tabdetalle_pagos` where parent =%s""",namecobro)
    resultado= obj_select[0][0]
    return resultado

def getNumeroFacturas(namecobro):
    obj_select = frappe.db.sql(""" select   count(name) from  `tabdetallepago_fac_ventas` where parent =%s""",namecobro)
    resultado= obj_select[0][0]
    return resultado

def updateSaldoFactura(doc):   
        sqlup="UPDATE  `tabFactura en Ventas` T1  INNER JOIN   `tabdetallepago_fac_ventas` T2    ON T1.name = T2. factura SET T1.saldo= T1.saldo + T2.totalfactura WHERE T2.parent =   '"+doc.name+"' "
        frappe.db.sql(sqlup)


 

