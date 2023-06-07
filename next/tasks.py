
import frappe, os

def enviar_al_sri():
    sql = "select ruc from tabEmisor where deshabilitado = 0  limit 1 "
    ruc = frappe.db.sql(sql)[0][0]
    os.system("""/home/frappe/frappe-bench/callfac.sh {0} {1} """.format(frappe.get_site_config().db_name , ruc) )
   