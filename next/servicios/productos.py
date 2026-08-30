import frappe

LIST_FIELDS = [
    "name",
    "codigo",
    "nombre",
    "productos_familia",
    "grupo",
    "deshabilitado",
]


@frappe.whitelist()
def listar_productos(texto=None, start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)

    or_filters = None
    if texto:
        like = f"%{texto}%"
        or_filters = [
            ["codigo", "like", like],
            ["nombre", "like", like],
        ]

    productos = frappe.get_list(
        "Productos",
        fields=LIST_FIELDS,
        or_filters=or_filters,
        order_by="modified desc",
        start=start,
        page_length=page_length,
    )

    total = len(
        frappe.get_list(
            "Productos",
            fields=["name"],
            or_filters=or_filters,
            limit_page_length=0,
        )
    )

    return {"data": productos, "total": total}
