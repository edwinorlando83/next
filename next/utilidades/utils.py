from __future__ import unicode_literals
import frappe 

 
def getcodigo(doc):
    if not doc.emisor:			 
        doc.emisor = frappe.defaults.get_user_default('emisor')     
    emisor = frappe.get_doc("Emisor",doc.emisor) 
    doc.codigo_pk =  emisor.iniciales + "_" + doc.nombre.replace(" ","_")

def getEmisor():
    lstemisor = frappe.db.get_list("Emisor" , fields=['name' ])
    if len(lstemisor) == 1:
        return lstemisor[0].name
    else:
        frappe.throw("No se ha configurado los datos de la Empresa")

def setEmisor(doc):    
    doc.emisor = getEmisor()

@frappe.whitelist()
def usa_facelec():
    emisor_name =  getEmisor()
    emisor = frappe.get_doc("Emisor",emisor_name)
    return emisor.usa_facelec






        