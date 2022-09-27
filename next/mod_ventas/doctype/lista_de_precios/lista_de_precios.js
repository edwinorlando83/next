frappe.ui.form.on('Lista de Precios', {
	refresh: function (frm) {

	}
});

/*
frappe.ui.form.on('listaprecios_productos', {
	productos: function (frm, cdt, cdn) {
		const doc = frappe.get_doc(cdt, cdn);
		var inproducto = doc.productos;
		if (doc.productos != undefined) {
			frappe.call({
				doc: frm.doc,
				method: 'getIvaPorcentaje',
				args: { inproducto: inproducto },
				callback: (r) => {
					doc.ivaporcentaje = r.message;
				},
			});
		}

	},
	precio: function (frm, cdt, cdn) {
		const doc = frappe.get_doc(cdt, cdn);
		if (doc.ivaporcentaje > 0) {
			var divv = 1 + (doc.ivaporcentaje / 100);
			doc.subtotal = doc.precio / divv;
			doc.iva = doc.precio - doc.subtotal;
		}
		else {
			doc.iva = 0;
			doc.subtotal = doc.precio;
		}
		frm.refresh_fields();
	}

});
*/

