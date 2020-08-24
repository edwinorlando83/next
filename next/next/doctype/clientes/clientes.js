 
frappe.ui.form.on('Clientes', {
	refresh: function(frm) {

	},
	validate: function(frm){
		var res = validarCedula(frm.doc.ruc) ; 	 
		if( res==0 && ( frm.doc.tipo_identificacion=='RUC-04' ||frm.doc.tipo_identificacion=='CEDULA-05')  )
		  frappe.throw(__("El # de cedula o ruc es incorrecto:" + frm.doc.ruc));

	},
	ruc: function(frm){		   
		var res = validarCedula(frm.doc.ruc) ; 	   
		if( res==0 && ( frm.doc.tipo_identificacion=='RUC-04' ||frm.doc.tipo_identificacion=='CEDULA-05')  )
		  frappe.throw(__("El # de cedula o ruc es incorrecto:" + frm.doc.ruc));

	}
	,
	telefono: function(frm){
              alert(frm.doc.nombre);
	}
});
