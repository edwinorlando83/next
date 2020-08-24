from __future__ import unicode_literals
from frappe import _


def get_data():
    return [
       
             {
            "label": _("Registros"),
            "items": [
             
                {
                    "type": "doctype",
                     "name": "Periodo Contable"
                },
                {
                    "type": "doctype",
                     "name": "Plan de Cuentas"
                }
                ,
                {
                    "type": "doctype",
                     "name": "Parametros"
                }
                ,
                {
                    "type": "doctype",
                     "name": "Libro Diario"
                }
            ]
        } 
        
       
        ]
