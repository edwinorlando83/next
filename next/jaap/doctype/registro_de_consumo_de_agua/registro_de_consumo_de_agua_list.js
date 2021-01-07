// Copyright (c) 2021, Ing. Orlando Cholota and contributors
// For license information, please see license.txt

frappe.listview_settings['Registro de Consumo de Agua'] = {
 
	onload: function(listview) {
		var method = "";

		listview.page.add_menu_item( "Generar Registros de lectura" , function() {

			var d = new frappe.ui.Dialog({
				title: 'Seleccione los datos',
				'fields': [
					 {'fieldname': 'anio', 'fieldtype': 'Select', 'options':['2018','2019','2020','2021','2022','2023','2024','2025','2026','2027','2028','2029'],'reqd': 1},
					 {'fieldname': 'mes', 'fieldtype': 'Select', 'options':['Enero','Febrero','Marzo','Abril','Mayo','Junio','Julio','Agosto','Septiembre','Octubre','Noviembre','Diciembre'],'reqd': 1},
				],
				primary_action: function(){
					d.hide();
					show_alert(d.get_values());
				}
			});
		//	d.fields_dict.ht.$wrapper.html('Hello World');
			d.show();

		 //	listview.call_for_selected_items(method, {"status": "Closed"});
		});

		 

	}
} ;
