# -*- coding: utf-8 -*-
# Copyright (c) 2019, orlando and contributors
# For license information, please see license.txt

from __future__ import unicode_literals
import frappe
from frappe.model.document import Document
import datetime
class InventarioInicial(Document):

    def after_insert(self):
        obj_tarifa = frappe.db.sql(""" SELECT  sum( precio_valorado * cantidad) FROM  tabii_producto where parent =%s """,
            self.name)
        self.costototal= obj_tarifa[0][0]
        self.save()

    def on_update (doc):
        if doc.docstatus == 1:
            #sqlup="update tabProductos p inner join  tabii_producto t on (  t.parent = '"+self.name+"' and t.producto = p.name )  set p.cantidad = p.cantidad +  t.cantidad"
            #frappe.db.sql(sqlup)
            for pro in doc.ii_producto:                                
                producto = frappe.get_doc("Productos", pro.producto) 
                contar = 0
                for proalmacen in producto.producto_almacen:
                     
                    if proalmacen.almacen == doc.almacen:
                        contar = contar +1 
                        proalmacenExiste = frappe.get_doc("producto_almacen",proalmacen.name )
                        if proalmacenExiste is not None :
                                proalmacenExiste.cantidad =  proalmacenExiste.cantidad  + pro.cantidad
                                proalmacenExiste.save()
                                #frappe.throw("proalmacenExiste is not None    " )

                     
                if contar == 0:
                    producto_almacen = producto.append("producto_almacen", {})              
                    producto_almacen.cantidad = pro.cantidad   
                    producto_almacen.almacen = doc.almacen  
                    producto.save()   

                kardex = frappe.new_doc("Kardex")
                kardex.fecha = datetime.datetime.now()
                kardex.detalle = "Inventario Incial"
                kardex.almacen = doc.almacen
                kardex.productos = pro.producto
                kardex.valoru = pro.precio_valorado
                kardex.cantidad = pro.cantidad
                kardex.total = pro.precio_valorado * pro.cantidad
                kardex.inventarioinicial = doc.name
                kardex.docstatus = 1
                kardex.insert()






