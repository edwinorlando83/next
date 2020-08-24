// Copyright (c) 2019, orlando and contributors
// For license information, please see license.txt

frappe.ui.form.on('Proveedores', {
	refresh: function(frm) {

	},
	validate: function(frm){
		var res = validarCedula(frm.doc.ruc) ; 
	 
		if( res==0    )
		  frappe.throw(__("El # de cedula o ruc es incorrecto:" + frm.doc.ruc));

	},
	ruc: function(frm){
		   
		var res = validarCedula(frm.doc.ruc) ; 	 
		if( res==0   )
		  frappe.throw(__("El # de cedula o ruc es incorrecto:" + frm.doc.ruc));

	}
});
