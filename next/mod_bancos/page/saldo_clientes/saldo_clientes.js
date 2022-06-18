var me;
var entidad;
frappe.pages['saldo_clientes'].on_page_load = function (wrapper) {
	me = this;
	var page = frappe.ui.make_app_page({
		parent: wrapper,
		title: 'Saldo Clientes',
		single_column: true
	});

	page.main.html(frappe.render_template("saldo_clientes", {}));

	entidad = frappe.ui.form.make_control({
		parent: page.main.find(".entidad"),
		df: {
			fieldtype: "Link",
			options: "Clientes",
			fieldname: "clientes",
			reqd: 1,
			change: function () {
				if (entidad.get_value()) {
					show_entidad_info(entidad.get_value());
					getsaldo(entidad.get_value());
				}
			}
		},
		only_input: true,
	});
	entidad.refresh();

	



}
function getsaldo (inentidad ) {
	frappe.call({
		"method": "next.mod_bancos.page.saldo_clientes.saldo_clientes.getSaldoCLiente",
		args: {
			cliente: inentidad
		},
		freeze: true,
		callback: function (r) {
			console.log(r.message);
			if (r.message == undefined) {
				data = ''
			 
			}
			else {
				drawDataSaldo(r.message);
			}

		}
	});
}
 function show_entidad_info (inentidad ) {
	frappe.call({
		"method": "next.mod_bancos.page.saldo_clientes.saldo_clientes.get_saldo_otros_egresos",
		args: {
			cliente: inentidad
		},
		freeze: true,
		callback: function (r) {

			console.log(r.message);
			if (r.message == undefined) {
				data = ''
				//drawError()
			}
			else {
				drawData(r.message);
			}

		}
	});
}

function drawDataSaldo(datos) {

	let html = `<div class="alert alert-warning">
	 Saldo total:$ ${formatMoney(datos.saldo, ".", ",") } 
	
	</div> `;
	me.page.main.find(".divResultadosaldo").html(html);
	
}
function drawData(datos) {
	let html = `<table class="GeneratedTable">
		<thead>
		  <tr>
			<th>#Cuota</th>
			<th>Fecha</th>
			<th>Valor</th>
			<th>Saldo Cuota</th>	
			<th>Atrasado</th>		 
		  </tr>
		</thead>
		<tbody>
		  
	 
	   `;
	let mostar = false;
	let sumac=0;
	datos.forEach((row) => {
		mostar = true;
		sumac+=row.saldo;
		html += `<tr>
			<td>${row.cuota_numero} </td>
			<td>${row.fecha} </td>
			<td>$ ${formatMoney(row.cuota_valor, ".", ",")} </td>
			<td>$ ${formatMoney(row.saldo)} </td>
			<td>${row.atrasado} </td>		 
		  </tr> `;

	});
	html += `	<tfoot>  <tr>
	<td colspan="3"  style="text-align:right;">Deuda de cuotas a la fecha:</td>
	<td>$ <b> ${formatMoney(sumac)} </b> </td>
  </tr>
  </tfoot></tbody>
	</table> `;

	if (mostar)
		me.page.main.find(".divResultado").html(html);
		else{
			me.page.main.find(".divResultado").html('<div class="alert alert-warning">No hay datos</div>');
		}
}
function abonar( ){
	if ( entidad.get_value().trim().length == 0 ) {
		frappe.msgprint("Seleccione un cliente");
		return;
	}


	let d = new frappe.ui.Dialog({
		title: 'Enter details',
		fields: [
			{
				label: 'VALOR EFECTIVO',
				fieldname: 'valor',
				fieldtype: 'Currency',
				reqd: 1
			},
			{
				label: '# Recivo',
				fieldname: 'num_recivo',
				fieldtype: 'Data'
			} 
		],
		primary_action_label: 'Aceptar',
		primary_action(values) {
			abonarsw(values);		 
			d.hide();
		}
	});
	
	d.show();


}
function abonarsw(values){

	frappe.call({
		"method": "next.mod_bancos.page.saldo_clientes.saldo_clientes.abonar",
		args: {
			cliente: entidad.get_value(),
			valor : values.valor
		},
		freeze: true,
		callback: function (r) {
			show_entidad_info(entidad.get_value());
			getsaldo(entidad.get_value());
			console.log(r.message); 
		}
	});

}
function formatMoney(amount, decimalCount = 2, decimal = ".", thousands = ",") {
	try {
		decimalCount = Math.abs(decimalCount);
		decimalCount = isNaN(decimalCount) ? 2 : decimalCount;

		const negativeSign = amount < 0 ? "-" : "";

		let i = parseInt(amount = Math.abs(Number(amount) || 0).toFixed(decimalCount)).toString();
		let j = (i.length > 3) ? i.length % 3 : 0;

		return negativeSign +
			(j ? i.substr(0, j) + thousands : '') +
			i.substr(j).replace(/(\d{3})(?=\d)/g, "$1" + thousands) +
			(decimalCount ? decimal + Math.abs(amount - i).toFixed(decimalCount).slice(2) : "");
	} catch (e) {
		console.log(e)
	}
};

