{ 
'name': 'Biblioteca',            
'version': '19.0.1.0.0',         
# nombre que se verá en Odoo 
# versión de Odoo + versión del módulo 
'summary': 'Catálogo de libros', # descripción corta 
'author': 'jesus',           
# pon aquí tu nombre 
'license': 'LGPL-3',             
'depends': ['base', 'contacts'],
'data': [
    'security/biblioteca_security.xml',
    'security/ir.model.access.csv',
    'data/tema_data.xml',
    'data/prestamo_sequence.xml',
    'views/libro_views.xml',
    'views/tema_views.xml',
    'views/prestamo_views.xml',
    'views/res_partner_views.xml',
],             
'application': True,             
} 
# licencia (evita un aviso) 
# necesita el núcleo de Odoo 
# archivos a cargar (aún ninguno) 
# es una aplicación (tendrá icono)