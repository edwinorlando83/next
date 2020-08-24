# -*- coding: utf-8 -*-
# Copyright (c) 2019, orlando and contributors
# For license information, please see license.txt

from __future__ import unicode_literals
import frappe, os
from frappe.model.document import Document

class Emisor(Document):
    def before_insert(self):
        ruta = os.path.abspath(frappe.get_site_path("public", "files"))
        directorio = ruta + "/xmls/"
        self.rutaxml = directorio
        self.rutafiles = ruta
