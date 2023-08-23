import frappe
#  bench --site nextweb execute  next.patches.traducciones.execute
def execute():
    pass
    """with open('/home/frappe/frappe-bench/apps/next/traducciones.csv', 'r') as openfile:
        for rw in openfile:	 
            cadena = rw.split(',')
            st = cadena[0]
            tt = cadena[1]
          
            existe = frappe.db.exists("Translation", {"source_text":st})
            if existe:
                tra=frappe.get_doc('Translation', {'source_text':st,'language':'es'})
            else:
                tra = frappe.new_doc("Translation")
            tra.source_text = st
            tra.translated_text = tt
            tra.save()
        return "Importado Correctamente"

        """
