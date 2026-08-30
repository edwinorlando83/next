import frappe

LIST_FIELDS = ["name", "num_fac", "ncliente", "fechaemision", "importetotal", "saldo", "estado", "docstatus"]


@frappe.whitelist()
def listar_facturas(texto=None, start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)

    or_filters = None
    if texto:
        like = f"%{texto}%"
        or_filters = [
            ["num_fac", "like", like],
            ["ncliente", "like", like],
        ]

    facturas = frappe.get_list(
        "Factura en Ventas",
        fields=LIST_FIELDS,
        or_filters=or_filters,
        order_by="creation desc",
        start=start,
        page_length=page_length,
    )

    total = len(
        frappe.get_list(
            "Factura en Ventas",
            fields=["name"],
            or_filters=or_filters,
            limit_page_length=0,
        )
    )

    return {"data": facturas, "total": total}


@frappe.whitelist()
def buscar_productos(texto, lista_precios, almacen):
    like = f"%{texto}%" if texto else "%"

    sql = """
        select p.name, p.nombre, p.codigo, p.esservicio, pa.cantidad as cantidad_disponible
        from tabProductos p
        inner join tabproducto_almacen pa on (p.name = pa.parent and pa.almacen = %(almacen)s)
        inner join tabfrmproductos_precios lp on (lp.productos = p.name and lp.lista_de_precios = %(lista)s)
        where p.esservicio = 0 and p.deshabilitado = 0
          and (p.nombre like %(like)s or p.codigo like %(like)s)
        union all
        select p.name, p.nombre, p.codigo, p.esservicio, 0 as cantidad_disponible
        from tabProductos p
        inner join tabfrmproductos_precios lp on (lp.productos = p.name and lp.lista_de_precios = %(lista)s)
        where p.esservicio = 1 and p.deshabilitado = 0
          and (p.nombre like %(like)s or p.codigo like %(like)s)
        order by 2
        limit 20
    """
    return frappe.db.sql(sql, {"almacen": almacen, "lista": lista_precios, "like": like}, as_dict=True)


@frappe.whitelist()
def precio_y_stock(producto, lista_precios, almacen):
    precios = frappe.db.sql(
        """select precio_siniva, ivaporcentaje from tabfrmproductos_precios
           where productos=%(producto)s and lista_de_precios=%(lista)s""",
        {"producto": producto, "lista": lista_precios},
        as_dict=True,
    )
    precio_sin_iva = float(precios[0].precio_siniva) if precios else 0

    prod = frappe.get_doc("Productos", producto)
    impuesto = frappe.get_doc("Impuestos Venta", prod.impuesto)

    cantidad_disponible = 99999
    if not prod.esservicio:
        stock = frappe.db.sql(
            """select cantidad from tabproducto_almacen where almacen=%(almacen)s and parent=%(producto)s""",
            {"almacen": almacen, "producto": producto},
            as_dict=True,
        )
        cantidad_disponible = stock[0].cantidad if stock else 0

    return {
        "producto": producto,
        "nombre": prod.nombre,
        "codigo": prod.codigo,
        "precio_sin_iva": precio_sin_iva,
        "tarifa_iva": impuesto.tarifa,
        "sri_iva": impuesto.sri_iva,
        "impuesto": prod.impuesto,
        "esservicio": prod.esservicio,
        "cantidad_disponible": cantidad_disponible,
    }


@frappe.whitelist()
def buscar_por_codigo(codigo, lista_precios, almacen):
    producto = frappe.db.get_value("Productos", {"codigo": codigo}) or frappe.db.get_value(
        "Productos", {"codbarra": codigo}
    )
    if not producto:
        frappe.throw(f"No existe un producto con el código: {codigo}")

    return precio_y_stock(producto, lista_precios, almacen)
