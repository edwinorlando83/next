// Copyright (c) 2019, orlando and contributors
// For license information, please see license.txt

frappe.ui.form.on('Productos', {
	refresh: function (frm) {

	},
	onload: function (frm) {
		getAlmacenes(frm);
		getListaPrecios(frm);
	},
	productos_familia: function (frm) {
		 if (frm.doc.productos_familia =='SERVICIOS') {
			 frm.set_value('esservicio', 1);
		 }
		 else
		 {
			frm.set_value('esservicio', 0);
		 }
	},
});

frappe.ui.form.on("productos_precios", {
	
	precio_siniva:function(frm, cdt, cdn){		  
		const docpp = frappe.get_doc(cdt, cdn);
		 frappe.db.get_doc('Impuestos Venta', frm.doc.impuesto)
         .then(doc => {
			
      
		let total = docpp.precio_siniva +( docpp.precio_siniva * doc.tarifa  /100)
        total = roundNumber(total, 2)
		docpp.precio = total;
		cur_frm.refresh_field("productos_precios");

    })

	}

});

function getAlmacenes(frm) {
	if (frm.is_new()) {
		frappe.db.get_list('Almacenes',
			{ fields: ['name'] }).then((res) => {
				console.log(res);
				res.forEach(function (item) {
					frm.add_child('producto_en_almacen', { almacen: item.name  });
				});
				
			
				frm.refresh_field('producto_en_almacen');
			});  
	}
}

function getListaPrecios(frm) {
	if (frm.is_new()) {
		frappe.db.get_list('Lista de Precios',
			{ fields: ['name'] }).then((res) => {
				console.log(res);
				res.forEach(function (item) {
					frm.add_child('productos_precios', { lista_precios: item.name , precio:0});
				});
				
			
				frm.refresh_field('productos_precios');
			});  
	}
}