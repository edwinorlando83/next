import frappe

def after_install ():
    config_app()

#def boot_session():
#    frappe.defaults.set_user_default("unidad", "U")

def config_app():
    impu = frappe.new_doc("Impuestos Venta")
    impu.nombre = "IVA 0%"
    impu.tarifa = 0.0
    impu.sri_iva = "0"
    impu.insert()

    impu = frappe.new_doc("Impuestos Venta")
    impu.nombre = "IVA 14%"
    impu.tarifa = 14
    impu.sri_iva = "3"
    impu.insert()
    
    impu = frappe.new_doc("Impuestos Venta")
    impu.nombre = "IVA 12%"
    impu.tarifa = 12
    impu.sri_iva = "2"
    impu.insert()

    unid = frappe.new_doc("Unidad de Medida")
    unid.nombre = "Unidad"
    unid.codigo = "U"
    unid.insert()

    caja = frappe.new_doc("lista_cajas")
    caja.nombre = "CAJA 1"
    caja.insert()
 