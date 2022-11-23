// Copyright (c) 2019, orlando and contributors
// For license information, please see license.txt

frappe.ui.form.on("notasCredito", {
  refresh: function (frm) { },
  btnregenerar: function (frm) {

   alert('ddddd');

    frappe.call({
      doc: frm.doc,
      method: "regenerar_xml",
      callback: r => {
        console.log(r.message)
        frappe.msgprint(r.message);
      }
    });

  },
  onload: function (frm) {
    /*frm.set_query("facturaventa", function(doc, cdt, cdn) {
      return {
        query: "next.next.doctype.notascredito.notascredito.get_facturas",
        filters: {
          cliente: frm.doc.cliente
        }
      };
    }); */

    frm.set_query("producto", "detalles_notascredito", function (doc, cdt, cdn) {
      if (frm.doc.tipo === "Devoluciones") {
        console.log(frm.doc.tipo);
        return {
          query: "next.next.doctype.notascredito.notascredito.get_productos",
          filters: {
            factura: frm.doc.facturaventa
          }
        };
      } else {
        console.log(frm.doc.tipo);
        return {
          filters: {
            esservicio: 1
          }
        };
      }
    });
  },

  cliente: function (frm) { }
});
