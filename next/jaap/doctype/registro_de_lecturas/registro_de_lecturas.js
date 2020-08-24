// Copyright (c) 2020, Ing. Orlando Cholota and contributors
// For license information, please see license.txt

frappe.ui.form.on('Registro de Lecturas', {
	refresh: function (frm) {

	}
 

});

frappe.ui.form.on("lectura_usuarios", {
 
	usuario: function(frm, cdt, cdn) {
	  const doc = frappe.get_doc(cdt, cdn);
	  if (doc !== undefined && doc !== null) {
		getMedidores(frm, doc, cdt, cdn);
	  }
	}
  });


  function getMedidores(frm, doc, cdt, cdn) {
	  
	alert('ok');
	/*
 
	if (doc.producto !== undefined && doc.producto !== null) {
	  frappe.call({
		doc: frm.doc,
		method: "getPrecioEiva",
		args: { inproducto: doc.producto, listaPrecio: frm.doc.listaprecios },
		callback: r => {         
		  frappe.model.set_value(cdt, cdn, "tarifa_iva", r.message[1]);
		  frappe.model.set_value(cdt, cdn, "preciounitario", r.message[0]);
		  frappe.model.set_value(cdt, cdn, "esservicio", r.message[2]);
		  
		}
	  });
	}*/
  }