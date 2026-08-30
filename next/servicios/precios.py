import frappe

LIST_FIELDS = [
    "name",
    "productos",
    "nproducto",
    "lista_de_precios",
    "precio_siniva",
    "precio_coniva",
    "iva",
    "ivaporcentaje",
]


@frappe.whitelist()
def listar_precios(lista_de_precios, texto=None, start=0, page_length=20):
    start = int(start)
    page_length = int(page_length)

    filters = [["lista_de_precios", "=", lista_de_precios]]

    or_filters = None
    if texto:
        like = f"%{texto}%"
        or_filters = [
            ["productos", "like", like],
            ["nproducto", "like", like],
        ]

    precios = frappe.get_list(
        "frmproductos_precios",
        fields=LIST_FIELDS,
        filters=filters,
        or_filters=or_filters,
        order_by="nproducto asc",
        start=start,
        page_length=page_length,
    )

    total = len(
        frappe.get_list(
            "frmproductos_precios",
            fields=["name"],
            filters=filters,
            or_filters=or_filters,
            limit_page_length=0,
        )
    )

    return {"data": precios, "total": total}
