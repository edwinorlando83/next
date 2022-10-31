import frappe
import datetime

@frappe.whitelist()
def get_saldo_otros_egresos(cliente):
    sql = """ select solicitud,name, cuota_numero , fecha,cuota_valor ,saldo ,  case when (fecha <= CURRENT_DATE() ) then 'SI' else 'NO' end atrasado from tabcliente_deudas  
    where saldo > 0  and cliente ='{0}'  
    order by fecha  """.format(cliente)
    return frappe.db.sql(sql,as_dict=True)

@frappe.whitelist()
def getSaldoCLiente(cliente):
    sql1 =""" select   IFNULL(  sum(saldo),0)   from tabcliente_deudas  where saldo > 0 and cliente ='{0}' """.format(cliente)
    sql2 = """ select IFNULL(  sum(saldo),0)  from `tabFactura en Ventas`   where saldo > 0 and cliente ='{0}' """.format(cliente)
    res1 = frappe.db.sql(sql1)
    res2 = frappe.db.sql(sql2)
    objcliente = frappe.get_doc("Clientes",cliente)
    saldo =0     
    saldo += float(res1[0][0])  
    saldo += float(res2[0][0])
    return { "cliente":objcliente, "saldo":saldo, "saldo_facturas":res2[0][0], "saldo_cuotas":res1[0][0]}


@frappe.whitelist()
def abonar(cliente,valor,num_recivo):
        txt=''
        if not num_recivo:
            txt = " #recivo: {0}".format(num_recivo)

        rc = frappe.new_doc("Registro de Cobros")
        rc.tipo = "CUOTAS"
        rc.fecha = datetime.datetime.now()
        rc.descripcion ="PAGO DE CUOTAS "  + txt 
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
        return rc.name
        


