import frappe
import datetime

@frappe.whitelist()
def get_saldo_otros_egresos(cliente):
    sql = """ select name, cuota_numero , fecha,cuota_valor ,saldo  from tabcliente_deudas  
    where saldo > 0  and cliente ='{0}'  and fecha <= CURRENT_DATE() 
    order by fecha  """.format(cliente)
    return frappe.db.sql(sql,as_dict=True)

@frappe.whitelist()
def abonar(cliente,valor):
        rc = frappe.new_doc("Registro de Cobros")
        rc.tipo = "CUOTAS"
        rc.fecha = datetime.datetime.now()
        rc.descripcion ="PAGO DE CUOTAS " 
        rc.clientes = cliente        
        rc.append("detalle_pagos", {"tipo":"EFECTIVO" ,"cantidad":float(valor)  })
        tmpvalor = float(valor)
        lstdeudas = get_saldo_otros_egresos(cliente)
        for deuda in lstdeudas:            
            if deuda.saldo <= tmpvalor:
                rc.append("detalle_cuotas_cobros", {"cliente_deudas":deuda.name ,"valor_pagado":deuda.saldo })
                tmpvalor = tmpvalor - deuda.saldo
            else:
                if tmpvalor > 0:
                    rc.append("detalle_cuotas_cobros", {"cliente_deudas":deuda.name ,"valor_pagado":tmpvalor })
                    tmpvalor = 0
            if tmpvalor == 0:
                break      
        rc.insert()
        rc.docstatus = 1
        rc.save()
        


