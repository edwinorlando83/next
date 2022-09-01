frappe.listview_settings["cuentasxcobrar_tmp"] = {
    refresh: function(listview) {
        //    listview.refresh()
    },
    onload: function(listview) {
        listview.page.add_menu_item(__("Sincronizar"), function() {
                frappe.call({
                    freeze: true,
                    freeze_message: "Procesando...",
                    method: "asimed.asimed.doctype.sync_sia_kento.sync_sia_kento.ejecutarJar",
                    callback: (r) => {
                        console.log(r.message)
                        if (r.message == true) {
                            addError()
                            listview.refresh()
                        }
                    }
                });
            }) 
    }
};

 