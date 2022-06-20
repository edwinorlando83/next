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
	  Cliente: <b> ${datos.cliente.nombres} </b>  CI/RUC: <b> ${datos.cliente.ruc} </b>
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
	let sumaatrasado=0;
	datos.forEach((row) => {
		mostar = true;
		sumac+=row.saldo;
		var color ='';
		if (row.atrasado == 'SI') {
			color='style="background-color:#E74C3C" ';
			sumaatrasado+=row.saldo;
		}
		html += `<tr ${color}  >
			<td>${row.cuota_numero} </td>
			<td>${row.fecha} </td>
			<td style="text-align:left;" >$ ${formatMoney(row.cuota_valor, ".", ",")} </td>
			<td style="text-align:left;" >$ ${formatMoney(row.saldo)} </td>
			<td>${row.atrasado} </td>		 
		  </tr> `;

	});
	html += `	<tfoot>  <tr>
	<td colspan="3"  style="text-align:right;"> <p>Total:</p>
	<p>Total atrasado:</p>
	</td>
	<td  style="text-align:left;" > <p> <b>$ ${formatMoney(sumac)} </b> </p> 
	<p> <b> $ ${formatMoney(sumaatrasado)} </b> </p>
	</td>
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
				fieldtype: 'Data',
				default: '',
			} 
		],
		primary_action_label: 'Aceptar',
		primary_action(values) {

			if(values.valor <=0){
				frappe.msgprint("El valor debe ser mayor a cero");
				return;
			}
			abonarsw(values);	
			 
			d.hide();
		}
	});
	
	d.show();


}
function abonarsw(values){
 

	let nrecivo = '';
	if (values.num_recivo != undefined) {
		nrecivo = values.num_recivo;
	}

	frappe.call({
		"method": "next.mod_bancos.page.saldo_clientes.saldo_clientes.abonar",
		args: {
			cliente: entidad.get_value(),
			valor : values.valor,
			num_recivo:nrecivo
		},
		freeze: true,
		callback: function (r) {
			show_entidad_info(entidad.get_value());
			getsaldo(entidad.get_value());


			var w1 = window.open(
				frappe.urllib.get_full_url("api/method/frappe.utils.print_format.download_pdf?" +
					"doctype=" + encodeURIComponent('Registro de Cobros') +
					"&name=" + encodeURIComponent(r.message) +
					"&format=" + encodeURIComponent('f_recivo') +
					"&no_letterhead=0"));
			
			if (!w1) {
						frappe.msgprint(__("Please enable pop-ups"));
						return;
					}
			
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

