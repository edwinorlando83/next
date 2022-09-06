import frappe

# bench --site  nextweb execute next.utilidades.acciones.actulizacxc
def actulizacxc():
    lst =  frappe.db.get_all("cuentasxcobrar",  filters={"docstatus": 0},fields=["name"])
    for rw in lst:
        cxc = frappe.get_doc("cuentasxcobrar",rw.name)
        cxc.docstatus = 1
        cxc.saldo = cxc.valor
        cxc.save()
    print("FIN")

    