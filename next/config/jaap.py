from __future__ import unicode_literals
from frappe import _


def get_data():
    return [
          {
            "label": _("Usuarios de Agua"),
            "items": [
                {
                    "type": "doctype",
                     "name": "Usuarios de Agua"
                },
                {
                    "type": "doctype",
                     "name": "Zonas",
                    "label": "Zonas/ Sectores"
                }
                
                ,
                {
                    "type": "doctype",
                     "name": "Registrar de Lecturas",
                    "label": "Registrar de Lecturas"
                }
                 ,
                {
                    "type": "doctype",
                     "name": "Parametros Agua",
                    "label": "Parametros"
                }


            ]
        }   
        ]
