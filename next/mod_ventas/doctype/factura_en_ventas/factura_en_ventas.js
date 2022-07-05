// Copyright (c) 2019, orlando and contributors
// For license information, please see license.txt
var frmVentas;
frappe.ui.form.on("Factura en Ventas", {


  onload: function (frm) {
    usa_facelec();

    frm.set_query("producto", "detalles_facventas", function (doc, cdt, cdn) {
      return {

        filters: {
          deshabilitado: 0

        }
      };
    });


    /*frm.set_query("producto", "detalles_facventas", function(doc, cdt, cdn) {
       return {
        query:
          "next.mod_ventas.doctype.factura_en_ventas.factura_en_ventas.get_productos",
        filters: {
          listaprecio: frm.doc.listaprecios,
          almacen: frm.doc.estab
        }
      };
    }); */


    /* frm.set_query("listaprecios", function( ) {  
       return {         
         filters: {
               almacen: frm.doc.estab
         }
       };
     });*/



  },

  refresh: function (frm) {
    frmVentas = frm;
  },
  validate(frm) {

    frm.barcode_ca = frm.clavedeacceso;

  },
  estab: function (frm) {
    getPuntosEmision(frm);
  },
  cliente(frm) {

    getDatosCliente(frm);
  },

  ride: function (frm) {
    if (frm.doc.estado == 'AUTORIZADO') {
      openInNewTab(frm.doc.clavedeacceso);
    }
    else {
      frappe.throw("El documento no esta Autorizado");
    }
  },
  generarxml: function (frm) {
    if (frm.doc.estado != 'AUTORIZADO') {
      if (frm.doc.estado == 'GENERADO') {
        frappe.throw(__("VALIDE LA FACTURA"));
      }
      else {
        frappe.call({
          doc: frm.doc,
          method: "generarxml",
          args: { clavedeacceso: frm.doc.clavedeacceso },
          callback: r => {
            frappe.show_alert({
              indicator: 'green',
              message: __('XML Generado...')
            });
          }
        });
      }
    }
    else {

      frappe.throw(__("LA FACTURA NO CONTIENE ERRORES"));
    }
  },
  btnnotacredito: function (frm) {
    if (frm.doc.estado != 'AUTORIZADO') {
      frappe.throw(__("La factura no esta autorizada por el SRI"));
    }
    else {


      frappe.prompt([
        {
          fieldname: "tipo",
          label: __("Tipo de Nota de Crédito"),
          fieldtype: "Select",
          options: [
            { "value": "Devoluciones", "label": "Devoluciones" },
            { "value": "Descuentos en Ventas", "label": "Descuentos en Ventas" },
          ],
          reqd: 1
        }
        /*   ,
           {
             fieldname: 'valor',
             label: __('Valor por Descuentos en Ventas'),
             fieldtype: 'Currency',
             reqd: 0,
             
           }    */

      ], (data) => {

        /*  if (data.tipo == 'Descuentos en Ventas' && data.valor == undefined  ) {        
            frappe.throw(__("Escriba el valor por Descuentos en Ventas" ));
          }
          else{
              data.valor = 0.0 ;
          }*/

        frappe.call({
          doc: frm.doc,
          method: "generarNotaCredito",
          args: {
            //  valor:  data.valor,
            tipo: data.tipo
          },
          callback: r => {
            console.log(r);
            frappe.show_alert({
              indicator: 'green',
              message: r.message
            });

            frappe.set_route("Form", "notasCredito", r.message);

          }
        });
      });


    }
  }

});
function openInNewTab(url) {
  url = "/files/docelec/" + url + ".pdf";
  var win = window.open(url, "_blank");
  win.focus();
}
frappe.ui.form.on("detalles_facventas", {
  cantidad: function (frm, cdt, cdn) {
    const doc = frappe.get_doc(cdt, cdn);
    calculaPrecioTotalxLinea(doc, cdt, cdn);
  },
  desporcentaje: function (frm, cdt, cdn) {
    const doc = frappe.get_doc(cdt, cdn);
    calculaPrecioTotalxLinea(doc, cdt, cdn);
  },

  producto: function (frm, cdt, cdn) {
    const doc = frappe.get_doc(cdt, cdn);
    if (doc !== undefined && doc !== null) {
      getPrecioEiva(frm, doc, cdt, cdn);
    }
  }
});

function getPrecioEiva(frm, doc, cdt, cdn) {
  if (doc.producto !== undefined && doc.producto !== null) {
    frappe.call({
    
      method: "next.mod_ventas.doctype.factura_en_ventas.factura_en_ventas.getPrecioEiva",
      args: {
        inproducto: doc.producto,
        listaPrecio: cur_frm.doc.listaprecios,
        inalmacen: cur_frm.doc.estab
      },
      callback: r => {
        frappe.model.set_value(cdt, cdn, "preciounitario", r.message[0]);
        frappe.model.set_value(cdt, cdn, "tarifa_iva", r.message[1]);
        calculaPrecioTotalxLinea(doc, cdt, cdn);
      }
    });
  }
}

function calculaPrecioTotalxLinea(doc, cdt, cdn) {
  var cantidad = doc.cantidad;
  var preciounitario = doc.preciounitario;
  var valordescuento = (preciounitario * doc.desporcentaje) / 100;
  valordescuento = roundNumber(valordescuento, 2);
  doc.descuento = valordescuento;
  var tarifa_iva = doc.tarifa_iva;

  var iva_valor = ((preciounitario - valordescuento) * cantidad * tarifa_iva) / 100;
  iva_valor = roundNumber(iva_valor, 2);

  var preciototalsinimpuesto = (preciounitario - valordescuento) * cantidad;
  var totallinea = preciototalsinimpuesto + iva_valor;


  totallinea = roundNumber(totallinea, 2);
  frappe.model.set_value(cdt, cdn, "totallinea", totallinea);
  frappe.model.set_value(cdt, cdn, "iva_valor", iva_valor);
  frappe.model.set_value(cdt, cdn, "preciototalsinimpuesto", preciototalsinimpuesto);

  var totalDescuentos = 0;
  var totalSinImpuestos = 0;
  var ImporteTotal = 0;
  var iva_total = 0;


  $.each(frmVentas.doc["detalles_facventas"], function (i, row) {
    totalDescuentos += row.descuento;
    totalSinImpuestos += row.preciototalsinimpuesto;
    ImporteTotal += row.totallinea;
    iva_total += row.iva_valor;
  });

  frmVentas.doc.totaldescuento = totalDescuentos;
  frmVentas.doc.totalsinimpuestos = totalSinImpuestos;
  frmVentas.doc.iva_total = iva_total;
  frmVentas.doc.importetotal = ImporteTotal;
  ImporteTotal = roundNumber(ImporteTotal, 2)
  frmVentas.doc.saldo = ImporteTotal;

  //frappe.model.round_floats_in( frmVentas.doc, ["importetotal", "iva_total"]);

  frmVentas.refresh_fields();
}

function getPuntosEmision(frm) {

  frappe.call({
    doc: frm.doc,
    method: "getPuntoEmision",
    args: { almacen: frm.get_field("estab").value },
    callback: r => {
      frm.doc.ptoemi = r.message;
      frm.refresh_fields();
    }
  });
}

function getDatosCliente(frm) {

  if (frm.doc.cliente != undefined)
    frappe.call({
      doc: frm.doc,
      method: "getDatosCliente",
      args: { name: frm.doc.cliente },
      callback: r => {
        console.log(r.message);
        frm.clear_table("infoadicional");
        frm.add_child('infoadicional', { nombre: 'Correo', valor: r.message.correo });
      }
    });
}


function usa_facelec() {
  frappe.call({
    "method": "next.utilidades.utils.usa_facelec",
    freeze: true,
    callback: function (r) {

      cur_frm.toggle_display(['formapago', 'infoadicional', 'sec_sri'], r.message == 1);
      // cur_frm.toggle_display(['num_fac'   ],r.message == 1);
      cur_frm.toggle_reqd('num_fac', r.message == 0);
      cur_frm.set_df_property("num_fac", "read_only", r.message == 1);
      cur_frm.doc.eslectronica = r.message;
    }
  });
}