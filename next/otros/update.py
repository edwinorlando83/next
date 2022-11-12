import frappe

# bench --site decorparquet.lexie.click execute next.otros.update.addprecioProducto
# bench --site nextweb execute next.otros.update.addprecioProducto
def addprecioProducto():
    lstprecios = frappe.db.get_list("Productos")
    for row in lstprecios:
        prod = frappe.get_doc("Productos",row.name)
        
        if  len(prod.productos_precios) == 0:
            prod.append("productos_precios", { "lista_precios": "VENTAS","precio_siniva":0, "precio":0})            
            prod.save()
            print(prod.name)
    
    print("FIN")
            