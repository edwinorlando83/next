# -*- coding: utf-8 -*-
# Copyright (c) 2019, orlando and contributors
# For license information, please see license.txt

from __future__ import unicode_literals
import frappe
from frappe.model.document import Document
import next.next.ecutils as ec
class notasCredito(Document):
    def on_update(self):
        if self.docstatus==1:
            ec.genenarXmlNC(self.clavedeacceso,self)

        
@frappe.whitelist()     
def get_facturas( doctype, txt, searchfield, start, page_len, filters):
        cond = ''
        if filters and filters.get('cliente'):
            
            cond = "and nombre   LIKE '%s'" % filters.get('nombre')
        #return frappe.db.sql(""" select  p.name, nombre, codigo, unidad , pa.cantidad, pa.almacen, lp.precio, lp.incluyeiva, lp.ivaporcentaje
        return frappe.db.sql("""  select name from `tabFactura en Ventas`
			where estado = 'AUTORIZADO' and 
            cliente=%s and
			notasCredito is null 
            """,  filters.get('cliente')  )

@frappe.whitelist()     
def facturaventa( doctype, txt, searchfield, start, page_len, filters):
        cond = ''
        if filters and filters.get('cliente'):
            
            cond = "and nombre   LIKE '%s'" % filters.get('nombre')
        #return frappe.db.sql(""" select  p.name, nombre, codigo, unidad , pa.cantidad, pa.almacen, lp.precio, lp.incluyeiva, lp.ivaporcentaje
        return frappe.db.sql("""  select name from `tabFactura en Ventas`
			where estado = 'AUTORIZADO' 
			and cliente=%s and
			notasCredito is null 
            """,  filters.get('cliente')  )

            
@frappe.whitelist()     
def get_productos( doctype, txt, searchfield, start, page_len, filters):
         if filters and filters.get('factura'):  
             return frappe.db.sql(""" select producto,preciounitario,cantidad from tabdetalles_facventas  where parent =%s """,  filters.get('factura')  )


