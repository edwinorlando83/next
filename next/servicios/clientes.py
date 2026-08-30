import frappe

LIST_FIELDS = [
    "name",
    "ruc",
    "tipo_identificacion",
    "nombres",
    "nombre_comercial",
    "telefono",
    "correo",
]


@frappe.whitelist()
def listar_clientes(texto=None, start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)

    or_filters = None
    if texto:
        like = f"%{texto}%"
        or_filters = [
            ["ruc", "like", like],
            ["nombres", "like", like],
            ["nombre_comercial", "like", like],
        ]

    clientes = frappe.get_list(
        "Clientes",
        fields=LIST_FIELDS,
        or_filters=or_filters,
        order_by="modified desc",
        start=start,
        page_length=page_length,
    )

    total = len(
        frappe.get_list(
            "Clientes",
            fields=["name"],
            or_filters=or_filters,
            limit_page_length=0,
        )
    )

    return {"data": clientes, "total": total}
