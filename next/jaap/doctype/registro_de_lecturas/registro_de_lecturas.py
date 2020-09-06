# -*- coding: utf-8 -*-
# Copyright (c) 2020, Ing. Orlando Cholota and contributors
# For license information, please see license.txt

from __future__ import unicode_literals
import frappe
from frappe.model.document import Document

class RegistrodeLecturas(Document):
	def after_insert(self):
		medidores = frappe.db.sql(""" select name,zona from `tabAsignar Medidor de Agua`  where zona=%s""" ,(self.zona) )
		for m  in medidores:
			self.append("lectura_usuarios", {"medidor":m[0] ,"lectura":0 })
		self.save()
		
	def on_update(self):
    		if self.docstatus==1:
    				comprobarLecturas(self)  

	def getMedidores(self, inusuario):
		obj  = frappe.db.sql(""" SELECT  medidor from tabUsuarioMedidor where parent =%s """,inusuario)
		return obj

def comprobarLecturas(doc):
	
	sql="""select count(*)   as count  from  tablectura_usuarios where zona='{0}' and parent = '{1}' and lectura = 0""".format(doc.zona, doc.name)
	contar = frappe.db.sql( sql,  as_dict=0)[0][0]
	if contar > 1 :
    		frappe.throw("No ha Registrado la lectura(s) de : "+ str(contar) + " Usuario(s)")
	