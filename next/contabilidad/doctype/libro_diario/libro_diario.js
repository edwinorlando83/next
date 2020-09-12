frappe.ui.form.on('Libro Diario', {
	onload: function (frm) {
		frm.set_query('cuenta', 'libro_cuenta', function (doc) {
			return {
				 
				filters: { "is_group": 0 }
			};
		});
	} 
	 
 
});