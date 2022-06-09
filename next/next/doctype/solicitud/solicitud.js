// Copyright (c) 2019, Ing. Orlando Cholota and contributors
// For license information, please see license.txt
var frmVentas;
frappe.ui.form.on('Solicitud', {
	refresh: function (frm) {
		frmVentas = frm;

	},
	onload: function (frm) {
		frm.set_query("producto", "detalle_solicitudcred", function (doc, cdt, cdn) {
			//const row = locals[cdt][cdn];
			return {
				query:
					"next.next.doctype.factura_en_ventas.factura_en_ventas.get_productos",
				filters: {
					listaprecio: frm.doc.listaprecios,
					almacen: frm.doc.estab
				}
			};
		});


		frm.set_query("listaprecios", function () {

			return {

				filters: {
					almacen: frm.doc.estab
				}
			};
		});



	},

	btngenerar: function (frm) {
		frappe.prompt([
			{
				fieldname: 'fecha_inicio',
				label: __('Fecha Inicio'),
				fieldtype: 'Date',
				reqd: 1,
			},

			{
				fieldname: 'numeroc',
				label: __('# Cuotas'),
				fieldtype: 'Int',
				reqd: 1,
			}

		], (data) => {



		});
	},
	estab: function (frm) {
		getPuntosEmision(frm);
	}

});
function getPuntosEmision(frm) {
	frappe.call({

		method: "next.next.doctype.factura_en_ventas.factura_en_ventas.getPuntoEmision",
		args: { almacen: frm.get_field("estab").value },
		callback: r => {
			console.log(r.message);
			frm.doc.ptoemi = r.message;
			frm.refresh_fields();
		}
	});
}

frappe.ui.form.on("detalle_solicitudcred", {
	cantidad: function (frm, cdt, cdn) {
		const doc = frappe.get_doc(cdt, cdn);
		calculaPrecioTotalxLinea(doc, cdt, cdn);
	},
	desporcentaje: function (frm, cdt, cdn) {
		const doc = frappe.get_doc(cdt, cdn);
		calculaPrecioTotalxLinea(doc, cdt, cdn);
	},

	producto: function (frm, cdt, cdn) {
		const doc = frappe.get_doc(cdt, cdn);
		if (doc !== undefined && doc !== null) {
			getPrecioEiva(frm, doc, cdt, cdn);
		}
	}
});
function calculosTotales(){
	var t_total = 0;
    $.each(cur_frm.doc.detalle_solicitudcred, function (i, row) {
		var valordescuento = (row.preciounitario * row.desporcentaje) / 100;
		row.descuento   = roundNumber(valordescuento, 4);
		var iva_valor = ((row.preciounitario - row.valordescuento) * row.cantidad * row.tarifa_iva) / 100;
		row.iva_valor  = roundNumber(iva_valor, 4);

    });
    cur_frm.doc.total_inventario = t_total;
    cur_frm.refresh_field('mercaderia');
    cur_frm.refresh_field('total_inventario');
    cur_frm.refresh_field('total_inventario_html');

	
}

function calculaPrecioTotalxLinea(doc, cdt, cdn) {
	var cantidad = doc.cantidad;
	var preciounitario = doc.preciounitario;
	var valordescuento = (preciounitario * doc.desporcentaje) / 100;
	valordescuento = roundNumber(valordescuento, 4);
	doc.descuento = valordescuento;
	var tarifa_iva = doc.tarifa_iva;
	var iva_valor = ((preciounitario - valordescuento) * cantidad * tarifa_iva) / 100;
	var preciototalsinimpuesto = (preciounitario - valordescuento) * cantidad;
	var totallinea = preciototalsinimpuesto + iva_valor;
	iva_valor = roundNumber(iva_valor, 4);
	totallinea = roundNumber(totallinea, 4);
	frappe.model.set_value(cdt, cdn, "totallinea", totallinea);
	frappe.model.set_value(cdt, cdn, "iva_valor", iva_valor);
	frappe.model.set_value(cdt,cdn,	"preciototalsinimpuesto",preciototalsinimpuesto	);
	var totalDescuentos = 0;
	var totalSinImpuestos = 0;
	var ImporteTotal = 0;
	var iva_total = 0;
	$.each(frmVentas.doc["detalle_solicitudcred"], function (i, row) {
		totalDescuentos += row.descuento;
		totalSinImpuestos += row.preciototalsinimpuesto;
		ImporteTotal += row.totallinea;
		iva_total += row.iva_valor;
	});
	frmVentas.doc.totaldescuento = totalDescuentos;
	frmVentas.doc.totalsinimpuestos = totalSinImpuestos;
	frmVentas.doc.iva_total = iva_total;
	frmVentas.doc.importetotal = ImporteTotal;
	ImporteTotal = roundNumber(ImporteTotal, 2)
	frmVentas.doc.saldo = ImporteTotal;

}
function getPrecioEiva(frm, doc, cdt, cdn) {
	if (doc.producto !== undefined && doc.producto !== null) {
		frappe.call({
			method: "next.next.doctype.factura_en_ventas.factura_en_ventas.getPrecioEiva",
			args: { inproducto: doc.producto, listaPrecio: frm.doc.listaprecios },
			callback: r => {
				frappe.model.set_value(cdt, cdn, "tarifa_iva", r.message[1]);
				frappe.model.set_value(cdt, cdn, "preciounitario", r.message[0]);

				calculaPrecioTotalxLinea(doc, cdt, cdn);
			}
		});
	}
}