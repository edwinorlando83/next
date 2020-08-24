// Copyright (c) 2019, orlando and contributors
// For license information, please see license.txt
 
frappe.ui.form.on('Kardex', {
	refresh: function(frm) {
             alert('S');
	}
}); 


frappe.query_reports["Kardex"] = {
	"filters": [	 
		{
			"fieldname":"fecha1",
			"label": "From Date",
			"fieldtype": "Data",
		 	"reqd": 1
		} 
	]
}
