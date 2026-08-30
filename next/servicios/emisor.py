import frappe
from frappe import _


def _get_emisor_name() -> str:
    emisores = frappe.get_all("Emisor", pluck="name", limit_page_length=1)
    if not emisores:
        frappe.throw(_("No existe un Emisor configurado todavía. Guarda primero los datos generales."))
    return emisores[0]


def _guardar_archivo(files_key: str, fieldname: str, is_private: int) -> str:
    if files_key not in frappe.request.files:
        frappe.throw(_("No se recibió ningún archivo."))

    upload = frappe.request.files[files_key]
    emisor_name = _get_emisor_name()

    # Mismo chequeo que usa el uploader nativo de Frappe (frappe.handler.upload_file):
    # solo quien tiene permiso de escritura sobre Emisor puede adjuntar archivos.
    frappe.get_doc("Emisor", emisor_name).check_permission("write")

    file_doc = frappe.get_doc(
        {
            "doctype": "File",
            "attached_to_doctype": "Emisor",
            "attached_to_name": emisor_name,
            "attached_to_field": fieldname,
            "folder": "Home",
            "file_name": upload.filename,
            "content": upload.stream.read(),
            "is_private": is_private,
        }
    ).save(ignore_permissions=True)
    # El save() de File actualiza automáticamente Emisor.<fieldname> con la nueva file_url.

    return file_doc.file_url


@frappe.whitelist()
def subir_logo():
    file_url = _guardar_archivo("logo", "logo", is_private=0)
    return {"ok": True, "file_url": file_url}


@frappe.whitelist()
def subir_firma_electronica():
    file_url = _guardar_archivo("firmaelectronica", "firmaelectronica", is_private=1)

    clave = frappe.form_dict.get("clave_firma")
    if clave:
        emisor_name = _get_emisor_name()
        frappe.db.set_value("Emisor", emisor_name, "clave_firma", clave)
        frappe.db.commit()

    return {"ok": True, "file_url": file_url}
