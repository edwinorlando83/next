frappe.query_reports["Reporte de cuentas por cobrar"] = {
	"filters": [
		{
			"fieldname":"cliente",
			"label": __("Usuario"),
			"fieldtype": "Link",
            options: "Clientes",
            reqd:1
		}
	]
} 
function consoleerp_hi(data) { 
    frappe.confirm(
        __('Desea Registrar el pago del la factura?'),
        function() {
            frappe.call({
                method:
                  "next.jaap.doctype.registro_de_lecturas.registro_de_lecturas.registarCobro",
                args: {
                    num_fac: data
                },
                callback: r => {
                  
                    frappe.show_alert({
                        indicator: 'green',
                        message:r.message
                      });       
                }
              });
        }
    ); 
}