// Copyright (c) 2019, orlando and contributors
// For license information, please see license.txt

frappe.ui.form.on('Productos', {
  refresh: function (frm) {
    crearvariante();
    frm.set_df_property('posee_variantes', 'read_only', frm.doc.variante_de != undefined)
  },
  validate(frm) {
    
  },
  posee_variantes: function(frm){
    if ( cur_frm.doc.posee_variantes == 1){
 
    cur_frm.clear_table('productos_precios');
  }
    else
    getListaPrecios(frm);

  },
  onload: function (frm) {
    getAlmacenes(frm);
    getListaPrecios(frm);
    if ( cur_frm.doc.posee_variantes == 1){
       
      /*if (frm.is_new()) {
        cur_frm.clear_table('productos_precios');
        frappe.db.get_list('atributo_productos',
          { fields: ['name', 'atpr_atributos'] }).then((res) => {       
          res.forEach(function (item) {
            frm.add_child('productos_lista_variantes', { atributo_productos:item.name ,etiquetas:item.atpr_atributos ,lista_precios: 'VENTAS',  precio: 0})
          });    
          frm.refresh_field('productos_lista_variantes');
        })
      }*/

    }
  },
  productos_familia: function (frm) {
    if (frm.doc.productos_familia == 'SERVICIOS') {
      frm.set_value('esservicio', 1);
    }else {
      frm.set_value('esservicio', 0);
    }
  }
})

frappe.ui.form.on('productos_precios', {
  precio_siniva: function (frm, cdt, cdn) {
    const docpp = frappe.get_doc(cdt, cdn);
    frappe.db.get_doc('Impuestos Venta', frm.doc.impuesto)
      .then(doc => {

        let total = docpp.precio_siniva + (docpp.precio_siniva * doc.tarifa / 100);
        total = roundNumber(total, 2);
        docpp.precio = total;
        cur_frm.refresh_field('productos_precios');
      })
  }

})

function getAlmacenes (frm) {
  if (frm.is_new()) {
    frappe.db.get_list('Almacenes',
      { fields: ['name'] }).then((res) => {
    
      res.forEach(function (item) {
        frm.add_child('producto_en_almacen', { almacen: item.name  });
      })

      frm.refresh_field('producto_en_almacen');
    })
  }
}

function getListaPrecios (frm) {
  if (frm.is_new()) {
    frappe.db.get_list('Lista de Precios',
      { fields: ['name'] }).then((res) => {
   
      res.forEach(function (item) {
        frm.add_child('productos_precios', { lista_precios: item.name,  precio: 0})
      })

      frm.refresh_field('productos_precios');
    })
  }
}
function crearvariante () {
  if (cur_frm.doc.posee_variantes == 1) {
    cur_frm.set_intro()
    cur_frm.set_intro('Este producto es una plantilla y no se puede utilizar en las transacciones.', true)

    cur_frm.add_custom_button(__('Show Variants'), function () {
      frappe.set_route('List', 'Productos', {'variante_de': cur_frm.doc.name})
    }, __('View'))
    cur_frm.add_custom_button('Crear Variantes', function () {
      let lstvariantes = ''
      cur_frm.doc.productos_lista_variantes.forEach(function (item) {
        lstvariantes += item.atributo_productos + '  '
      })

      frappe.confirm('Esta seguro de crear las variantes con los atributos de: ' + lstvariantes,
        () => {

          frappe.call({
            doc: cur_frm.doc,
            method: 'crearvariantes',

            callback: r => {
              frappe.show_alert({
                indicator: 'green',
                message: __(r.message)
              })
            }
          })
        }, () => {
          // action to perform if No is selected
        })
    })
  }
}
