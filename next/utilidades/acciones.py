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


###decor
""" 
CREATE TABLE tmp_productos_ok ( CODIGO int,   NOMBRE varchar(50),
CODIGO_GRUPOS_PRODUCTOS varchar(50) ,nomcat varchar(50) ,
ANCHO varchar(50) , ESPESOR varchar(50)  ,   LARGO varchar(50) ,
UNIDAD_MEDIDA varchar(50) ,
CANTIDAD_DISPONIBLE double,  PRECIO_PROMEDIO_VENTA double) 
SELECT P.CODIGO, P.NOMBRE,
P.CODIGO_GRUPOS_PRODUCTOS, CP.NOMBRE as nomcat,
P.ANCHO,P.ESPESOR ,P.LARGO,P.UNIDAD_MEDIDA,P.CANTIDAD_DISPONIBLE,P.PRECIO_PROMEDIO_VENTA 
FROM Productos P  INNER JOIN   grupos_productos GP ON (P.CODIGO_GRUPOS_PRODUCTOS = GP.CODIGO )
left JOIN CATEGORIA_PRODUCTOS CP ON (  P.CODIGO_CATEGORIA = cP.CODIGO )
left join MATERIALES M ON ( P.CODIGO_MATERIALES = M.CODIGO) 
order by NOMBRE

"""

# bench --site decorparquet.lexie.click execute next.utilidades.acciones.productos_decorparquet

 

def productos_decorparquet():
    lstfac = frappe.db.get_list('notasCredito',{ "sri_ambiente":'1' })
    for fac in lstfac:			 
        docfac= frappe.get_doc("notasCredito",fac.name)
        docfac.delete()	
    print("borro NC")
    
    sql = """ update `tabFactura en Ventas`  set docstatus=0 where sri_ambiente  <>  '2' or sri_ambiente is null """
    frappe.db.sql(sql)

    lstfac = frappe.db.get_list('Factura en Ventas',{ "sri_ambiente":'1'})
    for fac in lstfac:
        if frappe.db.exists("Kardex", {"factura_venta":fac.name}) :
            frappe.db.delete("Kardex", {"factura_venta":fac.name}) 
        docfac= frappe.get_doc("Factura en Ventas",fac.name)
        docfac.delete()
    print("borro Facturas")
    
    frappe.db.delete("frmproductos_precios")
    frappe.db.delete("Productos")
    lstprod = frappe.db.get_list('Productos')
    for prod in lstprod:
        prod= frappe.get_doc("Productos",prod.name)
        prod.delete()
    print("borro Productos")

    sql = """ select    CODIGO  ,   NOMBRE  ,
CODIGO_GRUPOS_PRODUCTOS   ,nomcat  ,
ANCHO   , ESPESOR    ,   LARGO  ,
UNIDAD_MEDIDA   ,
CANTIDAD_DISPONIBLE  ,  PRECIO_PROMEDIO_VENTA   
from tmp_productos_ok """
    lst = frappe.db.sql(sql,as_dict = 1)
    frappe.db.delete("Inventario Inicial")
    iniv = frappe.new_doc("Inventario Inicial")
    iniv.almacen = 'PRINCIPAL'
    for pro in lst:
        producto = frappe.new_doc("Productos")
        producto.productos_familia = 'INVENTARIOS'
        producto.codigo = pro.CODIGO
        producto.nombre = pro.NOMBRE
        producto.grupo = pro.nomcat
        producto.impuesto = 'IVA 0%'
        producto.prod_ancho = pro.ANCHO
        producto.prod_largo = pro.LARGO
        producto.prod_espesor =  pro.ESPESOR
        producto.unidad = pro.UNIDAD_MEDIDA
        producto.append("productos_precios", { "lista_precios": "VENTAS","precio_siniva":pro.PRECIO_PROMEDIO_VENTA, "precio":pro.PRECIO_PROMEDIO_VENTA})            
            
        producto.insert()
        if pro.CANTIDAD_DISPONIBLE > 0:
            iniv.append("ii_producto" , {"producto":producto.name ,   "cantidad":pro.CANTIDAD_DISPONIBLE, "precio_valorado" : 0 , "unidad_medida":pro.UNIDAD_MEDIDA } )

    iniv.insert()

    print("FIN")
        

 #bench --site nextweb execute next.utilidades.acciones.artemueble
  #bench --site artemueble.lexie.click execute next.utilidades.acciones.artemueble
def artemueble():
    lstfac = frappe.db.get_list('cuentasxcobrar',{ "docstatus":0})
    for item in lstfac:
        cc = frappe.get_doc("cuentasxcobrar", item.name)
        cc.docstatus = 1
        cc.save()
    print("FIN")
    
    
    

    


    