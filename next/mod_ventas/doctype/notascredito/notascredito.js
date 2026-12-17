// Copyright (c) 2019, orlando and contributors
// For license information, please see license.txt

frappe.ui.form.on("notasCredito", {
  refresh: function (frm) { 
    cur_frm.add_custom_button(__('VER RIDE'), function () {
      window.open(
        frappe.urllib.get_full_url("api/method/frappe.utils.print_format.download_pdf?"
            + "doctype=" + encodeURIComponent("notasCredito")
            + "&name=" + encodeURIComponent(cur_frm.doc.name)
            + "&format=" + encodeURIComponent('Ride_NotaCredito')
            + "&no_letterhead=0"));
		  }).css({'background-color':'#FCC60B','font-weight': 'bold' , 'color':'black'});

    if (frm.doc.docstatus == 1 && frm.doc.estado != 'AUTORIZADO') {
      frm.add_custom_button(__('Regenerar XML'), function () {
        regenerar_xml_nc(frm);
      });
    }
  },
  btnregenerar: function (frm) {
    regenerar_xml_nc(frm);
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


// Pregunta si se cambia la fecha de emisión a la fecha actual y luego
// regenera el XML y llama al firmador.
function regenerar_xml_nc(frm) {
  const hoy = frappe.datetime.str_to_user(frappe.datetime.get_today());
  const actual = frappe.datetime.str_to_user(frm.doc.fechaemision);

  const ejecutar = function (usar_fecha_actual) {
    d.hide();
    frappe.call({
      doc: frm.doc,
      method: "regenerar_xml",
      args: { usar_fecha_actual: usar_fecha_actual },
      freeze: true,
      freeze_message: __('Generando y firmando XML...'),
      callback: r => {
        const res = (r.message || {}).resultado;
        if (res === 'OK') {
          frappe.show_alert({ indicator: 'green', message: __('XML generado y enviado al firmador') });
        } else {
          frappe.msgprint({
            title: __('El firmador reportó un problema'),
            indicator: 'red',
            message: __('Resultado: {0}. Revise la sección "Logs del firmador (SRI)" para ver la salida y los errores.', [res || 'ERROR'])
          });
        }
        frm.reload_doc();
      },
      error: () => frm.reload_doc()
    });
  };

  const d = new frappe.ui.Dialog({
    title: __('Regenerar XML'),
    fields: [{
      fieldtype: 'HTML',
      options: `<p>${__('Fecha de emisión actual de la nota de crédito')}: <b>${actual}</b></p>
                <p>${__('¿Desea cambiarla a la fecha actual')} (<b>${hoy}</b>)?
                ${__('Se generará una nueva clave de acceso.')}</p>`
    }],
    primary_action_label: __('Sí, usar fecha actual'),
    primary_action: () => ejecutar(1),
    secondary_action_label: __('No, mantener la fecha'),
    secondary_action: () => ejecutar(0)
  });
  d.show();
}
