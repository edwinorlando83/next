# -*- coding: utf-8 -*-
# Copyright (c) 2020, Ing. Orlando Cholota and contributors
# For license information, please see license.txt

from __future__ import unicode_literals
import frappe
from frappe.model.document import Document

class RegistrodeLecturas(Document):
	def after_insert(self):
		medidores = frappe.db.sql(""" select name from `tabAsignar Medidor de Agua`  """ )
		for m  in medidores:
			self.append("lectura_usuarios", {"medidor":m[0] ,"lectuta":0 })
		self.save()

	def getMedidores(self, inusuario):
		obj  = frappe.db.sql(""" SELECT  medidor from tabUsuarioMedidor where parent =%s """,inusuario)
		return obj
