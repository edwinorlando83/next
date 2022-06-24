# -*- coding: utf-8 -*-
# Copyright (c) 2019, orlando and contributors
# For license information, please see license.txt

from __future__ import unicode_literals
import frappe
from frappe.model.document import Document
import next.next.ecutils as ec
import random
import datetime
from next.utilidades.utils import *

class FacturaenVentas(Document):

    def before_insert(self):
        setEmisor(self)
        #sql = """ select  ifnull(max(sec_interno),0) + 1 from  `tabFactura en Ventas`  where emisor ='{0}' """.format(self.emisor)
        #intcodigo_pk = str(frappe.db.sql(sql)[0][0])
        #self.sec_interno = int(intcodigo_pk)
        #self.codigo_pk = 'VENT'+ intcodigo_pk.zfill(6)

    @frappe.whitelist()
    def getPrecio(self, inproducto):
        precio = 0.0
        obj_precio_lista = frappe.db.sql(""" SELECT precio  FROM tablistaprecios_productos where productos=%s and parent ='Precios 1' """,inproducto)
        if obj_precio_lista:
            precio = obj_precio_lista[0][0]
        else:
            obj_precio_producto= frappe.db.sql(""" SELECT precio FROM  tabProductos where name=%s """,inproducto)
            if obj_precio_producto:
                precio = obj_precio_producto[0][0]

        return precio
    
    @frappe.whitelist()
    def getIvaTarifa(self, inproducto):
        if inproducto:
         getIvaTarifa(inproducto)

    def generarxml(self ):         
          ec.genenarXmlFacturas(self.clavedeacceso)
    def generarNotaCredito(self, tipo):
        notac = frappe.new_doc("notasCredito")
        notac.fechaemision = self.fechaemision
        notac.tipo = tipo
        notac.ptoemi = self.ptoemi
        notac.cliente = self.cliente
        notac.facturaventa = self.name
        notac.estab = self.estab      
        notac.razonmodificacion = tipo;
        notac.sri_establecimiento = self.sri_establecimiento
        generarnumNC(notac)      
        notac.totaldescuento =0.0
        notac.totalsinimpuestos = self.totalsinimpuestos
        notac.iva_total= self.iva_total
        notac.importetotal= self.importetotal
        notac.saldo=  self.saldo     
        notac.numdocmodificado = self.sri_establecimiento + "-"+ self.ptoemi+"-"+ str(self.secuencial).zfill(9)
        femix = (self.clavedeacceso[0:-47] + '/' + self.clavedeacceso[2:-45] + '/' + self.clavedeacceso[4:-41])
        notac.fechaemisiondocsustento = femix
        #notac.detalles_notascredito= docfac.
        #notac.infoadicional   
        #notac.estado
        for inf in self.infoadicional:
            notac.append('infoadicional',{
            "nombre":inf.nombre,
            "valor": inf.valor
             })

        if "Descuentos en Ventas" == tipo:
            ncdescuento= frappe.db.sql(""" select   c.name,codigo,codigoaux ,iv.tarifa from  tabCargos c inner join `tabImpuestos Venta` iv on( c.impuesto = iv.name )  where ncdescuento =1 """ )
            if ncdescuento:
                nombreCargo = ncdescuento[0][0]
                codigoprincipal = ncdescuento[0][1]
                codigoauxiliar = ncdescuento[0][2]
                tarifa = ncdescuento[0][3]
                 
            else:
                frappe.throw("Por favor Ingrese un Cargo desde la sección Otros->Cargos y marque la opción Utilizar para 'Descuento en ventas' en Notas de crédito")


            notac.append('cargos_detalle_nc', {
                    "cargos":  nombreCargo,
                    "codigoprincipal":codigoprincipal ,
                    "codigoauxiliar":codigoauxiliar ,
                    "descripcion": ' ',
                    "cantidad": 1 ,
                    "preciounitario":self.totalsinimpuestos ,
                    "descuento":0,
                    "preciototalsinimpuesto": self.totalsinimpuestos,
                    "tarifa_iva": tarifa,
                    "iva_valor":self.iva_total,
                    "totallinea":self.totalsinimpuestos
                })
        else:
            for pro in self.detalles_facventas:
                notac.append('detalles_notascredito', {
                    "producto":  pro.producto,
                    "codigoprincipal":pro.codigoprincipal ,
                    "codigoauxiliar":pro.codigoauxiliar ,
                    "descripcion": pro.descripcion,
                    "cantidad":pro.cantidad ,
                    "preciounitario":pro.preciounitario ,
                    "descuento":pro.descuento ,
                    "preciototalsinimpuesto": pro.preciototalsinimpuesto,
                    "tarifa_iva": pro.tarifa_iva,
                    "iva_valor": pro.iva_valor,
                    "totallinea":pro.totallinea
                })

        notac.insert()
        return notac.name
          

    @frappe.whitelist()
    def getPrecioEiva(self, inproducto,listaPrecio):
        if inproducto and listaPrecio :
         return getPrecioEiva( inproducto,listaPrecio)
    
    @frappe.whitelist()
    def getPuntoEmision(self,almacen):
        return getPuntoEmision(almacen)

    @frappe.whitelist()
    def getDatosCliente(self,name):        
        if name:           
            return frappe.get_doc("Clientes",name)

    def validate(self):
        ComprobarStock(self)
        if self.eslectronica == 1:
            generarnumfac (self)
        else:
            generarnumfacNoElectronica(self)

                 

    def on_update(self):
        
        if self.docstatus==1:                      
            updateStock(self)
            RegistarSalidaProductos(self)
            if self.eslectronica == 1:
                ec.genenarXmlFacturas(self.clavedeacceso)   
                
            if self.pagoefectivo == 1:
                registarCobro(self)
 

    def before_insert (doc):
        if doc.eslectronica == 1:
            generarnumfac (doc)
        else:
            generarnumfacNoElectronica(doc)

        doc.saldo=doc.importetotal

        
        
@frappe.whitelist()     
def get_productos( doctype, txt, searchfield, start, page_len, filters):
    cond = ''
    if  txt:
        cond = " and p.nombre   LIKE '%{0}%'".format(txt) 
        
           
    sql = """ 	select p.name,  nombre, codigo , p.impuesto ,pa.cantidad 
            from tabProductos p 
            inner join tabproducto_almacen pa on  ( p.name = pa.parent  )
            inner join tablistaprecios_productos lp on ( lp.productos = p.name  )
           where lp.parent = '{0}'   and  pa.almacen = '{1}'   {2}        
			union all         
          select p.name, p.nombre, p.codigo  , p.impuesto , 0
            from tabProductos p        
            inner join tablistaprecios_productos lp on ( lp.productos = p.name  )
            inner join `tabLista de Precios` pre on ( pre.name = lp.parent  )
            where  p.esservicio = 1
            and pre.almacen = '{1}'     {2} 
            order by 1 """.format(filters.get('listaprecio'),filters.get('almacen'),cond)
    
    return frappe.db.sql(sql)

@frappe.whitelist()
def getIvaTarifa (inproducto):
    if inproducto:
        obj_tarifa = frappe.db.sql(""" SELECT tarifa FROM  `tabImpuestos Venta` where nombre = (SELECT impuesto FROM  tabProductos where name =%s) """,inproducto)
        return obj_tarifa[0][0]

@frappe.whitelist()
def getPuntoEmision( almacen):
        puntoemi = " "
        if almacen:
            puntoemi =  frappe.db.sql(""" SELECT establecimiento FROM  tabAlmacenes where name=%s""",almacen)[0][0]
        return puntoemi

@frappe.whitelist()
def getPrecioEiva( inproducto,listaPrecio ):
        precio = 0.0
        cantidad =0.0
        obj_precio_lista = frappe.db.sql(""" SELECT precio FROM tablistaprecios_productos where productos=%s and parent =%s """,(inproducto,listaPrecio))
        if obj_precio_lista:
            precio = obj_precio_lista[0][0]
            
        else:
            obj_precio_producto= frappe.db.sql(""" SELECT precio , cantidad  FROM  tabProductos where name=%s """,inproducto)
            if obj_precio_producto:
                precio = obj_precio_producto[0][0]
                cantidad = obj_precio_lista[0][1]
        obj_tarifa = frappe.db.sql(""" SELECT tarifa FROM  `tabImpuestos Venta` where nombre = (SELECT impuesto FROM  tabProductos where name =%s) """,inproducto)
        esservicio = frappe.db.sql(""" SELECT esservicio   FROM  tabProductos where name =%s """,inproducto)
        arr = [precio, obj_tarifa[0][0],cantidad,esservicio[0][0]]
        return arr

def generarnumfac(doc):
        random.seed()
        obj_ambiente = frappe.db.sql("""select tipo_ambiente from tabEmisor """)
        if not obj_ambiente:
            frappe.throw("EL Ambiente no se ha establecido en el Emisor")

        sri_ambiente = obj_ambiente[0][0]

        obj_ruc = frappe.db.sql("""select ruc from tabEmisor """)

        if not obj_ruc:
            frappe.throw("EL ruc no se ha establecido en el Emisor")
        sri_ruc = obj_ruc[0][0]

        if len(sri_ruc ) < 13 :
            frappe.throw("El ruc para la firma electrónica no tiene 13 dígitos, Por favor diríjase al módulo de facturación,en la sección SRI y emisor para configurarlo correctamente")


        obj_estab = frappe.db.sql("""SELECT establecimiento FROM  tabAlmacenes where name = %s """,doc.estab)

        if not obj_estab:
            frappe.throw("EL establecimiento no se ha establecido en el Almacen")
        doc.sri_establecimiento = obj_estab[0][0]


        if str( sri_ambiente ).strip() == 'Pruebas':
            sri_ambiente = "1"
        else:
            sri_ambiente = "2"


        tipoComprobante='01'
        documento_inicial='F-'
        if sri_ambiente == "1":
                documento_inicial='P-'


        sqlnumfac="SELECT case when max(secuencial) is null then 1 else max(secuencial) + 1 end    FROM `tabFactura en Ventas` where sri_ambiente='{0}' and sri_establecimiento='{1}' and ptoemi='{2}' ".format(sri_ambiente, doc.sri_establecimiento,doc.ptoemi)
         
        objnumerofac =  frappe.db.sql(sqlnumfac)
        numerofac = str (int(objnumerofac[0][0]))     

        doc.secuencial= numerofac
        numerofac = numerofac.zfill(9)
 
        numfac_completo = doc.sri_establecimiento + doc.ptoemi +'-'+numerofac
        serie = doc.sri_establecimiento + doc.ptoemi
      
        doc.num_fac =documento_inicial+numfac_completo
         
        doc.sri_establecimiento = doc.sri_establecimiento
        doc.sri_ambiente = sri_ambiente


        claveacceso = ec.generarClaveAcesso( doc.fechaemision,tipoComprobante,sri_ruc,sri_ambiente,serie,numerofac)
        doc.clavedeacceso=claveacceso
        #ruta = os.path.dirname(__file__)
        #ruta = frappe.local.site
        # ruta = os.path.abspath(frappe.get_site_path("public", "files"))
        #frappe.throw(ruta)

def generarnumfacNoElectronica(doc):

        obj_estab = frappe.db.sql("""SELECT establecimiento FROM  tabAlmacenes where name = %s """,doc.estab)

        if not obj_estab:
            frappe.throw("EL establecimiento no se ha establecido en el Almacen")
        doc.sri_establecimiento = obj_estab[0][0]
        documento_inicial='O-'
        sqlnumfac="SELECT case when max(secuencial2) is null then 1 else max(secuencial2) + 1 end    FROM `tabFactura en Ventas` where  sri_establecimiento='{0}' and ptoemi='{1}' ".format( doc.sri_establecimiento,doc.ptoemi)
         
        objnumerofac =  frappe.db.sql(sqlnumfac)
        numerofac = str (int(objnumerofac[0][0]))     

        doc.secuencial2= numerofac
        numerofac = numerofac.zfill(9)
 
        numfac_completo = doc.sri_establecimiento + doc.ptoemi +'-'+numerofac
        serie = doc.sri_establecimiento + doc.ptoemi
      
        doc.num_fac =documento_inicial+numfac_completo
       
         


def registarCobro(doc):
    if doc.pagoefectivo == 1:
        rc = frappe.new_doc("Registro de Cobros")
        rc.tipo = "FACTURA"
        rc.fecha = datetime.datetime.now()
        rc.descripcion ="Pago en EFECTIVO de la factura: " + doc.num_fac
        rc.clientes = doc.cliente
        
        rc.append("detalle_pagos", {"tipo":"EFECTIVO" ,"cantidad":doc.importetotal  })
        rc.append("detallepago_fac_ventas", {"factura":doc.name ,
            "totalfactura":doc.importetotal ,
            "cantidad":doc.importetotal })
      
        rc.insert()
        rc.docstatus = 1
        rc.save()
        doc.saldo = 0
       

def RegistarSalidaProductos(doc):
    if doc.bajarstock == 1:
        for pro in doc.detalles_facventas:
            if pro.esservicio == 0:      
                kardex = frappe.new_doc("Kardex")
                kardex.fecha = datetime.datetime.now()
                kardex.detalle = "VENTA"
                kardex.almacen = doc.estab
                kardex.productos = pro.producto
                kardex.valoru = pro.preciounitario
                kardex.cantidad = pro.cantidad
                kardex.total = pro.preciounitario * pro.cantidad
                kardex.factura_venta = doc.name
                kardex.docstatus = 1
                kardex.insert()

def ComprobarStock(doc):
    msg=""
    for pro in doc.detalles_facventas:
        prodc = frappe.get_doc("Productos", pro.producto)
        existe = False
        for pa in prodc.producto_almacen:
            if pa.almacen == doc.estab:
                existe = True
                if pa.cantidad < pro.cantidad:
                    msg = "El stock del producto: " + pro.producto + " es insuficiente, " + "Existen: " + str(pa.cantidad) + " Solicitados: " + str(pro.cantidad)
                    frappe.throw(msg)
        if not existe and pro.esservicio == 0:
            frappe.throw("El producto: " + pro.producto + " no tiene un stock en el almacen: " + doc.estab)

    

def updateStock(doc):
    if doc.bajarstock == 1:
        sqlup=" update tabproducto_almacen p inner join  tabdetalles_facventas t on (  t.parent = '"+doc.name+"' and t.producto = p.parent  ) inner join `tabFactura en Ventas` fac on ( fac.name = t.parent  and fac.estab = p.almacen )  set p.cantidad = p.cantidad -  t.cantidad    "
        frappe.db.sql(sqlup)


def generarnumNC(doc):
        random.seed()
        obj_ambiente = frappe.db.sql("""select tipo_ambiente from tabEmisor """)
        if not obj_ambiente:
            frappe.throw("EL Ambiente no se ha establecido en el Emisor")

        sri_ambiente = obj_ambiente[0][0]

        obj_ruc = frappe.db.sql("""select ruc from tabEmisor """)

        if not obj_ruc:
            frappe.throw("EL ruc no se ha establecido en el Emisor")
        sri_ruc = obj_ruc[0][0]

        obj_estab = frappe.db.sql("""SELECT establecimiento FROM  tabAlmacenes where name = %s """,doc.estab)

        if not obj_estab:
            frappe.throw("EL establecimiento no se ha establecido en el Almacen")
        doc.sri_establecimiento = obj_estab[0][0]


        if str( sri_ambiente ).strip() == 'Pruebas':
            sri_ambiente = "1"
        else:
            sri_ambiente = "2"


        tipoComprobante='04'
        documento_inicial='N-'
        if sri_ambiente == "1":
                documento_inicial='P-'


        sqlnumfac="SELECT case when max(secuencial) is null then 1 else max(secuencial) + 1 end    FROM `tabnotasCredito` where sri_ambiente='{0}' and sri_establecimiento='{1}' and ptoemi='{2}' ".format(sri_ambiente, doc.sri_establecimiento,doc.ptoemi)
         
        objnumerofac =  frappe.db.sql(sqlnumfac)
        numerofac = str (int(objnumerofac[0][0]))

        doc.secuencial= numerofac
        numerofac = numerofac.zfill(9)
        numfac_completo = doc.sri_establecimiento +doc.ptoemi+'-'+numerofac
        serie = doc.sri_establecimiento + doc.ptoemi
      
        doc.num_nota =documento_inicial+numfac_completo
         
        doc.sri_establecimiento = doc.sri_establecimiento
        doc.sri_ambiente = sri_ambiente


        claveacceso = ec.generarClaveAcesso( doc.fechaemision,tipoComprobante,sri_ruc,sri_ambiente,serie,numerofac)
        doc.clavedeacceso=claveacceso
        #ruta = os.path.dirname(__file__)
        #ruta = frappe.local.site
        # ruta = os.path.abspath(frappe.get_site_path("public", "files"))
        #frappe.throw(ruta)





