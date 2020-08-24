// Copyright (c) 2020, Ing. Orlando Cholota and contributors
// For license information, please see license.txt

frappe.ui.form.on('Estudiantes', {
	// refresh: function(frm) {

	// }
	nombres: function(frm) {
		concatenar(frm);
	},
	apellidos: function(frm) {
		concatenar(frm);
	}
});
 
function concatenar(frm){
  frm.doc.nombrecompleto =  frm.doc.nombres + ' ' + frm.doc.apellidos;
}
