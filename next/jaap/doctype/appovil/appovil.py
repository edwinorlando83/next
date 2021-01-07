# -*- coding: utf-8 -*-
# Copyright (c) 2021, Ing. Orlando Cholota and contributors
# For license information, please see license.txt

from __future__ import unicode_literals
import frappe, os
from frappe.model.document import Document
import sqlite3
class Appovil(Document):
	def generar(self):
		ruta = os.path.abspath(frappe.get_site_path("public", "files"))
		conn = sqlite3.connect(ruta+'/appmovildb.db')
		c = conn.cursor()


