# -*- coding: utf-8 -*-
# Copyright (c) 2019, Ing. Orlando Cholota and contributors
# For license information, please see license.txt

from __future__ import unicode_literals
import frappe
from frappe.model.document import Document
import datetime

class Solicitud(Document):
	def on_update(self):
		insert_cliente_deudas(self)
		if self.docstatus==1:                      
			updateStock(self)
			RegistarSalidaProductos(self)
			registarCobro(self)

	def validate(self):
            ComprobarStock(self)
        
  
def registarCobro(doc):
	if doc.entrada >0 or doc.extra >0:
		rc = frappe.new_doc("Registro de Cobros")
		rc.tipo = "OTROS"
		rc.fecha = datetime.datetime.now()
		rc.descripcion ="Entrada:{0}  Extra:{1}  ".format(doc.entrada,doc.extra)
		rc.clientes = doc.cliente
		rc.solicitud = doc.name 
		total =  doc.entrada + doc.extra 
		rc.append("detalle_pagos", {"tipo":"EFECTIVO" ,"cantidad":total  })      
		rc.insert()
		rc.docstatus = 1
		rc.save()
		doc.saldo = 0

def ComprobarStock(doc):
    msg=""
    for pro in doc.detalle_solicitudcred:
        prodc = frappe.get_doc("Productos", pro.producto)
        existe = False
        for pa in prodc.producto_almacen:
            if pa.almacen == doc.estab:
                existe = True
                if pa.cantidad < pro.cantidad:
                    msg = "El stock del producto: " + pro.producto + " es insuficiente, " + "Existen: " + str(pa.cantidad) + " Solicitados: " + str(pro.cantidad)
                    frappe.throw(msg)
        if not existe and pro.esservicio == 0:
            frappe.throw("El producto: " + pro.producto + " no tiene un stock en el almacen: " + doc.estab)

def RegistarSalidaProductos(doc):
    if doc.bajarstock == 1:
        for pro in doc.detalle_solicitudcred:
            if pro.esservicio == 0:      
                kardex = frappe.new_doc("Kardex")
                kardex.fecha = doc.fechaemision
                kardex.detalle = "SOLICITUD DE CREDITO"
                kardex.almacen = doc.estab
                kardex.productos = pro.producto
                kardex.valoru = pro.preciounitario
                kardex.cantidad = pro.cantidad
                kardex.total = pro.preciounitario * pro.cantidad
                kardex.solicitud = doc.name
                kardex.docstatus = 1
                kardex.insert()

def updateStock(doc):
    if doc.bajarstock == 1:
        sqlup=" update tabproducto_almacen p inner join  tabdetalle_solicitudcred t on (  t.parent = '"+doc.name+"' and t.producto = p.parent  ) inner join `tabFactura en Ventas` fac on ( fac.name = t.parent  and fac.estab = p.almacen )  set p.cantidad = p.cantidad -  t.cantidad    "
        frappe.db.sql(sqlup)

def insert_cliente_deudas(self):
		if self.docstatus == 1:
			for dt in self.solicitud_coutas:    			
				cliente_deudas = frappe.new_doc("cliente_deudas")
				cliente_deudas.cliente = self.cliente
				cliente_deudas.cuota_numero = dt.numero
				cliente_deudas.cuota_valor = dt.valor
				cliente_deudas.fecha = dt.fecha
				cliente_deudas.solicitud = self.name
				cliente_deudas.saldo = dt.valor
				cliente_deudas.insert()
		


		 
