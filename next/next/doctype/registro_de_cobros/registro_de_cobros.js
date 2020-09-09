// Copyright (c) 2019, orlando and contributors
// For license information, please see license.txt

frappe.ui.form.on('Registro de Cobros', {
	onload: function (frm) {
		frm.set_query('factura','detallepago_fac_ventas', function(doc) {
			return {
				query: "next.next.doctype.registro_de_cobros.registro_de_cobros.getFacturasPendientesdePago",
				filters: {"cliente": frm.doc.clientes}  
			};
		});
	}
});

 


frappe.ui.form.on('detalle_pagos', {
	
	refresh: function (frm) {

	}, tipo: function (frm, cdt, cdn) {
		var fm = frm.fields_dict['detalle_pagos'].grid.fields_map;
		var doc = locals[cdt][cdn];
		if (doc.tipo == 'EFECTIVO') {

			fm.banco.reqd = 0;
			fm.cheque.reqd = 0;
			fm.cheque_fecha.reqd = 0;
			fm.banco.read_only = 1;
			fm.cheque.read_only = 1;
			fm.dep_cuenta.read_only = 1;
			fm.dep_numero.read_only = 1;
			fm.cheque_fecha.read_only = 1;
			fm.ret_numero.reqd = 0;
			fm.ret_iva.reqd = 0;
			fm.ret_renta.reqd = 0;
			fm.ret_fecha.reqd = 0;
	 
			fm.ret_numero.read_only = 1;
			fm.ret_iva.read_only = 1;
			fm.ret_renta.read_only = 1;
			fm.ret_fecha.read_only = 1;
			fm.ret_observacion.read_only = 1;
			fm.voucher.reqd = 0;
			fm.voucher.read_only = 1;

		}
		if (doc.tipo == 'CHEQUE') {

			console.log(fm.banco);
			fm.banco.reqd = 1;
			fm.cheque.reqd = 1;
			fm.cheque_fecha.reqd = 1;
			fm.banco.read_only = 0;
			fm.cheque.read_only = 0;
			fm.cheque_fecha.read_only = 0;
		}
		if (doc.tipo == 'TARJETA') {
 
			fm.voucher.reqd = 1;
			fm.voucher.read_only = 0;

			fm.banco.reqd = 0;
			fm.cheque.reqd = 0;
			fm.cheque_fecha.reqd = 0;
			fm.banco.read_only = 1;
			fm.cheque.read_only = 1;
			fm.dep_cuenta.read_only = 1;
			fm.dep_numero.read_only = 1;
			fm.cheque_fecha.read_only = 1;
			fm.ret_numero.reqd = 0;
			fm.ret_iva.reqd = 0;
			fm.ret_renta.reqd = 0;
			fm.ret_fecha.reqd = 0;
	 
			fm.ret_numero.read_only = 1;
			fm.ret_iva.read_only = 1;
			fm.ret_renta.read_only = 1;
			fm.ret_fecha.read_only = 1;
			fm.ret_observacion.read_only = 1;

		}
		
	
		if (doc.tipo == 'DEPOSITO BANCARIO'|| doc.tipo ==  'TRANSFERENCIA BANCARIA') {
 
			fm.dep_cuenta.read_only = 0;
			fm.dep_numero.read_only = 0;
			fm.dep_cuenta.reqd = 1;
			fm.dep_numero.reqd = 1;

			fm.voucher.reqd = 0;
			fm.voucher.read_only = 1;
			fm.banco.reqd = 0;
			fm.cheque.reqd = 0;
			fm.cheque_fecha.reqd = 0;
			fm.banco.read_only = 1;
			fm.cheque.read_only = 1;		
			fm.cheque_fecha.read_only = 1;
			fm.ret_numero.reqd = 0;
			fm.ret_iva.reqd = 0;
			fm.ret_renta.reqd = 0;
			fm.ret_fecha.reqd = 0;
	 
			fm.ret_numero.read_only = 1;
			fm.ret_iva.read_only = 1;
			fm.ret_renta.read_only = 1;
			fm.ret_fecha.read_only = 1;
			fm.ret_observacion.read_only = 1;

		}
		
		if (doc.tipo == 'RETENCIONES') {
 

			fm.ret_numero.reqd =1;
			fm.ret_iva.reqd = 1;
			fm.ret_renta.reqd = 1;
			fm.ret_fecha.reqd = 1;
	 
			fm.ret_numero.read_only = 0;
			fm.ret_iva.read_only = 0;
			fm.ret_renta.read_only = 0;
			fm.ret_fecha.read_only = 0;
			fm.ret_observacion.read_only = 0;

			fm.voucher.reqd = 0;
			fm.voucher.read_only = 1;
			fm.banco.reqd = 0;
			fm.cheque.reqd = 0;
			fm.cheque_fecha.reqd = 0;
			fm.banco.read_only = 1;
			fm.cheque.read_only = 1;
			fm.dep_cuenta.read_only = 1;
			fm.dep_numero.read_only = 1;
			fm.cheque_fecha.read_only = 1;
		}
		
	
		frm.refresh_fields();



	}
});
