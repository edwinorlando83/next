from __future__ import unicode_literals
import frappe 

 
def getcodigo(doc):
    if not doc.emisor:			 
        doc.emisor = frappe.defaults.get_user_default('emisor')     
    emisor = frappe.get_doc("Emisor",doc.emisor) 
    doc.codigo_pk =  emisor.iniciales + "_" + doc.nombre.replace(" ","_")
        