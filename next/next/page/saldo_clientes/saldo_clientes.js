frappe.pages['saldo_clientes'].on_page_load = function(wrapper) {
	var page = frappe.ui.make_app_page({
		parent: wrapper,
		title: 'Saldo Clientes',
		single_column: true
	});
}