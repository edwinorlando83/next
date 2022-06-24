# -*- coding: utf-8 -*-
# Copyright (c) 2019, orlando and contributors
# For license information, please see license.txt

from __future__ import unicode_literals
import frappe
from frappe.model.document import Document
import datetime
from next.utilidades.utils import *
class FacturadeCompras(Document):
   
    def before_insert(self):
        setEmisor(self)
        #sql = """ select  ifnull(max(sec_interno),0) + 1 from  `tabFactura de Compras`  where emisor ='{0}' """.format(self.emisor)
        #intcodigo_pk = str(frappe.db.sql(sql)[0][0])
        #self.sec_interno = int(intcodigo_pk)
        #self.codigo_pk = 'COMP-'+ intcodigo_pk.zfill(6)

    def on_update(self):
        if self.docstatus==1:			
            updateStock(self)
            RegistarIngresoProductos(self)
            if self.pagoefectivo == 1:
                registarPago(self)
                self.saldo=0.0

def updateStock(doc):


    if doc.incrementarstock == 1: 
        for item in doc.detalles_faccompras:
            producto = frappe.get_doc("Productos",item.producto)         
            proalmacen =     frappe.db.exists("producto_almacen", {"parent":producto.name, "almacen": doc.almacen  })
            if not proalmacen :
                producto.appened("producto_almacen", {"almacen":doc.almacen,"cantidad":item.cantidad})
                
            else:
                proalmacen.cantidad = proalmacen.cantidad + item.cantidad
                
            producto.save()          

 

def RegistarIngresoProductos(doc):
    if doc.incrementarstock == 1:
        for pro in doc.detalles_faccompras:
            kardex = frappe.new_doc("Kardex")
            kardex.fecha = datetime.datetime.now()
            kardex.detalle = "COMPRAS"
            kardex.productos = pro.producto
            kardex.valoru = pro.preciounitario
            kardex.cantidad = pro.cantidad
            kardex.total = pro.preciounitario * pro.cantidad
            kardex.factura_compra = doc.name
            kardex.docstatus = 1
            kardex.insert()

def registarPago(doc):
        rc = frappe.new_doc("Registro de Pagos")
        rc.fecha = datetime.datetime.now()
        rc.descripcion ="Pago en EFECTIVO de la factura: " + doc.num_fac
        rc.proveedores = doc.proveedor
        rc.docstatus = 1
       
        rc.append("detalle_pagos", {"tipo":"EFECTIVO" ,"cantidad":doc.importetotal  })       
        rc.append("detallepago_fac_compras", {"factura":doc.name ,"valor_apagar":doc.importetotal  })

        #frappe.throw(str(doc.importetotal) +str(doc.name) )
        rc.insert()
        doc.registrocobro = rc.name


