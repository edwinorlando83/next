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
            if self.posee_variantes == False:
                if frappe.db.exists("frmproductos_precios", { "lista_de_precios":item.lista_precios,  "productos":self.name}):                
                    itemprod = frappe.get_doc("frmproductos_precios", { "lista_de_precios":item.lista_precios,  "productos":self.name})     
                    itemprod.precio_siniva = item.precio_siniva                
                    itemprod.save()                

                else:
                    itemprod = frappe.new_doc("frmproductos_precios")
                    itemprod.productos = self.name
                    itemprod.lista_de_precios = item.lista_precios
                    itemprod.precio_siniva  = item.precio_siniva        
                    itemprod.insert()  
            


    @frappe.whitelist()
    def crearvariantes( self):
        longitud = len(self.productos_lista_variantes)
        cont = 0
        if longitud == 1:
            atprod = frappe.get_doc("atributo_productos", self.productos_lista_variantes[0].atributo_productos) 
            for  lst in atprod.atributo_valor:
                #newprod = frappe.new_doc("Productos")
                maestro = frappe.get_doc("Productos", self.name)
                
                newprod = frappe.copy_doc(maestro)
                newprod.atributo_productos = []
                newprod.nombre = self.nombre+ "_"+atprod.atpr_abreviatura + "_"+lst.atri_valor
                newprod.variante_de   = self.name
                newprod.posee_variantes = False
                newprod.atributo_valor = lst.name
                newprod.save()
                cont += 1
        return  "Se ha generado " + str(cont) + " productos"


 
             



@frappe.whitelist()     
def movil_get_productos(  ):      
    sql = """ select p.name, d.productos , d.precio , d.iva , d.subtotal , p.imagen from  nextdb.tablistaprecios_productos d inner join nextdb.`tabLista de Precios` l on ( d.parent  = l.name) inner join nextdb.tabProductos p on ( d.productos  = p.name  ) where preciomovil = 1"""     
    return frappe.db.sql(sql)

