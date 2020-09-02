from __future__ import unicode_literals
from frappe import _


def get_data():
    return [
          {
            "label": _("Usuarios de Agua"),
            "items": [
                 {
                    "type": "doctype",
                     "name": "Medidor"
                },
                {
                    "type": "doctype",
                     "name": "Usuarios de Agua"
                }, 
                
                {
                    "type": "doctype",
                     "name": "Asignar Medidor de Agua",
                     "label": "Asignar Medidor de Agua"
                }, 
                {
                    "type": "doctype",
                     "name": "Zonas",
                    "label": "Zonas/ Sectores"
                } 
                ,
                {
                    "type": "doctype",
                     "name": "Registro de Lecturas",
                    "label": "Registro de Lecturas"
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
