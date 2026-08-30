frappe.query_reports["Reporte de cuentas por cobrar"] = {
	"filters": [
		{
			"fieldname": "cliente",
			"label": __("Cliente"),
			"fieldtype": "Link",
			options: "Clientes",
			reqd: 1
		}
	]
}
