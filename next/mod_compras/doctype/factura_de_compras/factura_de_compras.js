// Copyright (c) 2019, orlando and contributors
// For license information, please see license.txt
var frmCompras;
frappe.ui.form.on("Factura de Compras", {
  refresh: function(frm) {
    frmCompras = frm;

    

    frm.set_query("factura_aplica" , function ( ) {
      return {

        filters:[ 
          ['tipo_comprobante', '=', '01 - Factura' ],
          ['proveedor', '=', cur_frm.doc.proveedor ],
       
        ]
      };
    }); 
    
 

  },
  num_fac: function(frm) {
   // validadNumerofactura(frm.doc.num_fac);
  },
  validate: function(frm) {
   // validadNumerofactura(frm.doc.num_fac);
  },

  cliente: function(frm) {
    //	getDatosCliente(frm);
  }
});
frappe.ui.form.on("detalles_faccompras", {
  cantidad: function(frm, cdt, cdn) {
    const doc = frappe.get_doc(cdt, cdn);
    calculaPrecioTotalxLinea(doc, cdt, cdn);
  },
  descuento: function(frm, cdt, cdn) {
    const doc = frappe.get_doc(cdt, cdn);
    calculaPrecioTotalxLinea(doc, cdt, cdn);
  },
  preciounitario: function(frm, cdt, cdn) {
    const doc = frappe.get_doc(cdt, cdn);
    calculaPrecioTotalxLinea(doc, cdt, cdn);
  },

  producto: function(frm, cdt, cdn) {
    const doc = frappe.get_doc(cdt, cdn);
    if(doc != undefined && doc.producto != undefined )
    getPrecioEiva(frm, doc.producto, cdt, cdn);
  }
});

function calculaPrecioTotalxLinea(doc, cdt, cdn) {
  var cantidad = doc.cantidad;
  
  var preciounitario = doc.preciounitario;
  var descuento = doc.descuento;
  var tarifa_iva = 0;
  var iva_valor = 0;
  if( cur_frm.doc.tipo_comprobante !='02 - Nota o boleta de venta')
  {
    tarifa_iva = doc.tarifa_iva;
    iva_valor = ((preciounitario - descuento) * cantidad * tarifa_iva) / 100;
    iva_valor =  roundNumber(iva_valor,2);
  
  }


  var preciototalsinimpuesto = (preciounitario - descuento) * cantidad;
  var totallinea = preciototalsinimpuesto + iva_valor;
 

  frappe.model.set_value(cdt, cdn, "totallinea", totallinea);
  frappe.model.set_value(cdt, cdn, "iva_valor", iva_valor);
  frappe.model.set_value(
    cdt,
    cdn,
    "preciototalsinimpuesto",
    preciototalsinimpuesto
  );

  var totalDescuentos = 0;
  var totalSinImpuestos = 0;
  var ImporteTotal = 0;
  var iva_total = 0;
  $.each(frmCompras.doc["detalles_faccompras"], function(i, row) {
    totalDescuentos += row.descuento;
    totalSinImpuestos += row.preciototalsinimpuesto;
    ImporteTotal += row.totallinea;
    iva_total += iva_valor;
  });

  frmCompras.doc.totaldescuento = totalDescuentos;
  frmCompras.doc.totalsinimpuestos = totalSinImpuestos;
  frmCompras.doc.iva_total = iva_total;
  frmCompras.doc.importetotal =     ImporteTotal ;
  frmCompras.doc.saldo =   ImporteTotal ;
  frmCompras.refresh_fields();
}

function getPrecioEiva(frm, inproducto, cdt, cdn) {
  frappe.call({
    method:
      "next.mod_ventas.doctype.factura_en_ventas.factura_en_ventas.getIvaTarifa",
    args: {
      inproducto: inproducto
    },
    callback: r => {
     
      frappe.model.set_value(cdt, cdn, "tarifa_iva", r.message);
    }
  });
}

function validadNumerofactura(num_fac) {
  var res = validarNumeroFactura(num_fac);
  if (res != "OK") frappe.throw(res);
}
