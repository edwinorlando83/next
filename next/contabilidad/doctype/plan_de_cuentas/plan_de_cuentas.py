# -*- coding: utf-8 -*-
# Copyright (c) 2020, Ing. Orlando Cholota and contributors
# For license information, please see license.txt

from __future__ import unicode_literals
import frappe
from frappe.utils.nestedset import NestedSet

class PlandeCuentas(NestedSet):
	def on_update(self):
		sqlup=" update  `tabPlan de Cuentas` set is_group = 1 where name = '"+self.parent_plan_de_cuentas +"'   "
		frappe.db.sql(sqlup)
