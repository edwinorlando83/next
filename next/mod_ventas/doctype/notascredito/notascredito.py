# -*- coding: utf-8 -*-
# Copyright (c) 2019, orlando and contributors
# For license information, please see license.txt

from __future__ import unicode_literals
import frappe
from frappe.model.document import Document
import next.next.ecutils as ec
from next.utilidades.utils import *
class notasCredito(Document):
    def before_insert (doc):
        setEmisor(doc)
    
    def validate(self):
         self.iva_actual = getIvaActual()

         #Ruc Proveedor obligatorio en información adicional
         contiene_ruc_proveedor = False
         for inf in self.infoadicional:
             if inf.nombre == 'Ruc Proveedor':
                 contiene_ruc_proveedor = True
         if contiene_ruc_proveedor == False:
             self.append("infoadicional",{"nombre":"Ruc Proveedor", "valor":"1793206040001"})
        
    def on_update(self):
        if self.docstatus==1:
            if self.esdescuento == 0:
                for item in self.detalles_notascredito:
                    cant = item.cantidad * -1
                    insert_kardex( "DEVOLUCIÓN - NC", self.estab,item.producto,item.preciounitario, cant,item.name )               
                
                #sql = """ update `tabFactura en Ventas` set  docstatus = 2    where name='{0}' """.format(self.facturaventa)
                #frappe.db.sql(sql) 
            
            ec.genenarXmlNC(self.clavedeacceso, self, "Envío al firmador (al validar)")
             
            registarCobroNC(self,self.facturaventa)

    @frappe.whitelist()
    def regenerar_xml(self, usar_fecha_actual=0):
        """Vuelve a generar el XML de la nota de crédito y llama al firmador.

        Si usar_fecha_actual es verdadero, primero cambia la fecha de emisión a
        hoy y genera una nueva clave de acceso con la misma serie y secuencial
        (la fecha forma parte de la clave de acceso y del <fechaEmision> del XML).
        """
        if self.docstatus != 1:
            frappe.throw("Primero debe validar (enviar) la nota de crédito.")
        if self.estado == 'AUTORIZADO':
            frappe.throw("La nota de crédito ya está AUTORIZADA por el SRI, no se puede regenerar el XML.")
        if not self.clavedeacceso or len(self.clavedeacceso) != 49:
            frappe.throw("La nota de crédito no tiene una clave de acceso válida.")

        if frappe.utils.cint(usar_fecha_actual):
            hoy = frappe.utils.today()
            clave = self.clavedeacceso
            nueva_clave = ec.generarClaveAcesso(
                hoy,
                clave[8:10],   # tipo de comprobante (04)
                clave[10:23],  # ruc
                clave[23:24],  # ambiente
                clave[24:30],  # serie (establecimiento + punto de emisión)
                clave[30:39],  # secuencial
            )
            self.db_set({
                "fechaemision": hoy,
                "clavedeacceso": nueva_clave,
                "barcode_ca": ec.get_svg_from_text_code128(nueva_clave),
            })
            # Confirmar antes de llamar al firmador, que se conecta a la misma
            # base de datos y debe ver la nueva clave de acceso.
            frappe.db.commit()

        accion = "Regenerar XML" + (" (fecha actual)" if frappe.utils.cint(usar_fecha_actual) else "")
        try:
            ec.genenarXmlNC(self.clavedeacceso, self, accion)
        except Exception:
            # Error al armar el XML (antes de llegar al firmador): se deja en el
            # log y se confirma para que no se pierda con el rollback del error.
            frappe.db.rollback()
            ec.registrar_log_firmador_nc(self, accion + " - error al generar XML",
                {"resultado": "ERROR", "error": frappe.get_traceback()})
            frappe.db.commit()
            raise
        ultimo = self.logs_firmador[-1] if self.logs_firmador else None
        return {
            "clavedeacceso": self.clavedeacceso,
            "fechaemision": str(self.fechaemision),
            "resultado": ultimo.resultado if ultimo else None,
            "codigo_salida": ultimo.codigo_salida if ultimo else None,
        }


def registarCobroNC(notacredito,factura):      
    doc = frappe.get_doc("Factura en Ventas",factura)
    rc = frappe.new_doc("Registro de Cobros")
    rc.tipo = "FACTURA"
    rc.fecha = datetime.datetime.now()
    rc.descripcion ="Pago con NOTA DE CRÉDITO : " + notacredito.num_nota
    rc.clientes = notacredito.cliente        
    rc.append("detalle_pagos", {"tipo":"NOTA DE CREDITO" ,"notacredito":notacredito.name ,"cantidad":notacredito.importetotal  })
    rc.append("detallepago_fac_ventas", {"factura":factura ,
        "totalfactura":doc.importetotal ,
        "saldo":doc.saldo,
        "cantidad":notacredito.importetotal })
    
    rc.insert()
    rc.docstatus = 1
    rc.save()
   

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


def getIvaActual( ):
      iva_actual = frappe.db.get_single_value("configuraciones_generales","iva_actual") 
      if iva_actual:
          dociva = frappe.get_doc("Impuestos Venta",iva_actual)
          return  str(dociva.tarifa)
      else:
          return "12" 
