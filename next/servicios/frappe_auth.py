# Copyright (c) 2024, Tu Empresa and contributors
# For license information, please see license.txt

import frappe
from frappe.auth import LoginManager


@frappe.whitelist(allow_guest=True)
def login(usr, pwd):
    try:
        login_manager = LoginManager()
        login_manager.authenticate(user=usr, pwd=pwd)
        login_manager.post_login()

        api_key, api_secret = _get_or_create_api_keys(frappe.session.user)
        roles = frappe.get_roles(frappe.session.user)

        return {
            "ok": True,
            "message": "Autenticación correcta",
            "data": {
                "user": frappe.session.user,
                "full_name": login_manager.full_name,
                # Token para autenticar las siguientes llamadas desde Angular
                # (Authorization: token <api_key>:<api_secret>) sin depender de cookies.
                "token": f"token {api_key}:{api_secret}",
                "roles": roles,
            },
            "roles": roles,
        }

    except frappe.exceptions.AuthenticationError:
        frappe.clear_messages()
        frappe.local.response["http_status_code"] = 401
        frappe.local.response["message"] = {
            "ok": False,
            "message": "Credenciales inválidas",
        }


def _get_or_create_api_keys(user):
    """Genera API Key y Secret para un usuario si no existen."""
    user_doc = frappe.get_doc("User", user)

    if not user_doc.api_key:
        user_doc.api_key = frappe.generate_hash(length=15)

    if not user_doc.api_secret:
        user_doc.api_secret = frappe.generate_hash(length=15)

    user_doc.save(ignore_permissions=True)
    frappe.db.commit()

    api_secret = frappe.utils.password.get_decrypted_password("User", user, fieldname="api_secret")
    return user_doc.api_key, api_secret
