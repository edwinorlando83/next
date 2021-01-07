// Copyright (c) 2020, Ing. Orlando Cholota and contributors
// For license information, please see license.txt

frappe.ui.form.on('Plan de Cuentas', {
	// refresh: function(frm) {

	// }
	setup: function(frm) {
 
		frm.add_fetch('parent_plan_de_cuentas', 'root_type', 'root_type');
	},
});
