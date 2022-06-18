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
					show_entidad_info(entidad.get_value(), me);
					//   get_datos_fee(entidad.get_value(), me);
				}
			}
		},
		only_input: true,
	});
	entidad.refresh();

	var show_entidad_info = function (inentidad, me) {
		frappe.call({
			"method": "next.mod_bancos.page.saldo_clientes.saldo_clientes.get_saldo_otros_egresos",
			args: {
				cliente: inentidad
			},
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



}
function drawData(datos) {
	let html = `<table class="GeneratedTable">
		<thead>
		  <tr>
			<th>#Cuota</th>
			<th>Fecha</th>
			<th>Valor</th>
			<th>Saldo Cuota</th>		 
		  </tr>
		</thead>
		<tbody>
		  
	 
	   `;
	let mostar = false;
	datos.forEach((row) => {
		mostar = true;
		html += `<tr>
			<td>${row.cuota_numero} </td>
			<td>${row.fecha} </td>
			<td>$ ${formatMoney(row.cuota_valor, ".", ",")} </td>
			<td>$ ${formatMoney(row.saldo)} </td>		 
		  </tr> `;

	});
	html += `	</tbody>
	</table> `;

	if (mostar)
		me.page.main.find(".divResultado").html(html);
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
		callback: function (r) {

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

