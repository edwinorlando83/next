# -*- coding: utf-8 -*-
# Copyright (c) 2019, orlando and contributors
# For license information, please see license.txt

from __future__ import unicode_literals
import frappe
from frappe.model.document import Document
from next.utilidades.utils import *

class Productos(Document):
    def before_insert(self):
        setEmisor(self)
        #sql = """ select ifnull(max(sec_interno),0) + 1 from  tabProductos where emisor ='{0}' """.format(self.emisor)
        #intcodigo_pk = str(frappe.db.sql(sql)[0][0])
        #self.sec_interno = int(intcodigo_pk)
        #self.codigo_pk = 'PROD-'+ intcodigo_pk.zfill(6)
    def on_update(self):
        prod = frappe.get_doc("Productos", self.name)

        for item in prod.productos_precios:
            lisp = frappe.get_doc("Lista de Precios", item.lista_precios)
            existe= False
            for rw in lisp.listaprecios_productos:
                if rw.productos == prod.name  :
                    existe = True
                    break
            if existe :
                itemprod= frappe.get_doc("listaprecios_productos", {"parent":item.lista_precios, "productos":prod.name})
                itemprod.precio = item.precio 
                objiva = frappe.get_doc("Impuestos Venta", prod.impuesto)                 
                itemprod.subtotal =  item.precio / ( 1 + (objiva.tarifa/100))
                itemprod.subtotal = round(itemprod.subtotal,2) 
                itemprod.ivaporcentaje = objiva.tarifa
                itemprod.iva = itemprod.precio  - itemprod.subtotal 
                itemprod.save()
            else:
                objiva = frappe.get_doc("Impuestos Venta", prod.impuesto)                 
                subtotal =  item.precio / ( 1 + (objiva.tarifa/100))  
                subtotal = round(subtotal,2)
                ivaporcentaje = objiva.tarifa
                iva = item.precio  -  subtotal 
                lisp.append("listaprecios_productos", {"productos":prod.name, "precio":item.precio , "subtotal": subtotal, "ivaporcentaje":ivaporcentaje, "iva":iva})            
                lisp.save()





@frappe.whitelist()     
def movil_get_productos(  ):      
    sql = """ select p.name, d.productos , d.precio , d.iva , d.subtotal , p.imagen from  nextdb.tablistaprecios_productos d inner join nextdb.`tabLista de Precios` l on ( d.parent  = l.name) inner join nextdb.tabProductos p on ( d.productos  = p.name  ) where preciomovil = 1"""     
    return frappe.db.sql(sql)

