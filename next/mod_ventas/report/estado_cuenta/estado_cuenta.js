frappe.query_reports["estado_cuenta"] = {
    "filters": [
        {
            "fieldname": "p_cliente",
            "fieldtype": "Link",
            "label": "Cliente",
            "options": "Clientes",
            "width": "125" , "reqd": 1
        },

    ],onload: function(report) {
       
    }
}
// var origParseFloat = frappe.query_report.refresh();
