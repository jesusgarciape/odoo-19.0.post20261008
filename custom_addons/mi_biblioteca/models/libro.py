from odoo import fields, models

class BibliotecaLibro(models.Model):
    _name = 'biblioteca.libro'
    _description = 'Libro'

    name = fields.Char(string='Título', required=True)
    autor = fields.Char(string='Autor')
    isbn = fields.Char(string='ISBN')
    fecha_publicacion = fields.Date(string='Fecha de publicación')
    paginas = fields.Integer(string='Páginas')
    disponible = fields.Boolean(string='Disponible', default=True)
    tema_ids = fields.Many2many('biblioteca.tema', string='Temas')

