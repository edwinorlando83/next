
frappe.ui.form.on('Clientes', {
	refresh: function (frm) {

	},
	cliente_sucursales_on_form_rendered: function (frm) {

	},
	validate: function (frm) {
		var res = validarCedula(frm.doc.ruc);
		if (res == 0 && (frm.doc.tipo_identificacion == 'RUC-04' || frm.doc.tipo_identificacion == 'CEDULA-05'))
			frappe.throw(__("El # de cedula o ruc es incorrecto:" + frm.doc.ruc));

	},
	ruc: function (frm) {

	}
	,
	telefono: function (frm) {

	}
});

frappe.ui.form.on('cliente_sucursales', {  
    clsu_provincia(frm, cdt, cdn) {  
        // frm: current ToDo form
        // cdt: child DocType 'Dynamic Link'
        // cdn: child docname (something like 'a6dfk76')
        // cdt and cdn are useful for identifying which row triggered this event
	 
		getCantones(frm, cdt, cdn);
    },
	clsu_canton(frm, cdt, cdn) {  
        
	 
		getParroquias(frm, cdt, cdn);
    }
});

function getCantones(frm, cdt, cdn){
	var fm = cur_frm.fields_dict["cliente_sucursales"].grid.fields_map;
	const doc = frappe.get_doc(cdt, cdn);
	frappe.call({
		method: "next.next.doctype.dpa.dpa.get_cantones",
		freeze: true,
		freeze_message: "Buscar...",
		args: {
			provincia:	doc.clsu_provincia
		},	 
		callback: (r) => {		
			cur_frm.fields_dict.cliente_sucursales.grid.update_docfield_property('clsu_canton', 'options',  r.message);		 
		},
	});
}
function getParroquias(frm, cdt, cdn){
	var fm = cur_frm.fields_dict["cliente_sucursales"].grid.fields_map;
	const doc = frappe.get_doc(cdt, cdn);
	frappe.call({
		method: "next.next.doctype.dpa.dpa.get_parroquia",
		freeze: true,
		freeze_message: "Buscar...",
		args: {
			provincia:	doc.clsu_provincia,
			canton:	doc.clsu_canton
		},	 
		callback: (r) => {		
			cur_frm.fields_dict.cliente_sucursales.grid.update_docfield_property('clsu_parroquia', 'options',  r.message);		 
		},
	});
}

