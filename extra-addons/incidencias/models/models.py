# -*- coding: utf-8 -*-

from odoo import models, fields, api


class incidencias_empresas(models.Model):
    _name = 'incidencias.empresas'
    _description = 'incidencias.empresas'

    name = fields.Char(string="Nombre")
    sector = fields.Char(string="Sector")
    fundation = fields.Integer(string="Año de Fundación")
    imagen = fields.Binary(string="Logo Corporativo")
    proyectos = fields.One2many("project.project", "empresa", string="Proyectos")


class incidencias_proyectos(models.Model):
    _inherit = 'project.project'

    empresa = fields.Many2one("incidencias.empresas", string="empresa")
    tarea_ids = fields.One2many('incidencias.tareas', 'proyecto_id', string="Tareas"
    )
    

class IncidenciasTareas(models.Model):
    _name = 'incidencias.tareas'
    _description = 'Tareas del proyecto'

    name = fields.Char(string="Nombre de la tarea", required=True)
    fecha_limite = fields.Date(string="Fecha límite")
    programador_ids = fields.Many2one(
        'res.users',  
        string="Usuario que realiza la tarea",
        help="Selecciona un usuario registrado en el sistema"
    )
    proyecto_id = fields.Many2one(
        'project.project', 
        string="Proyecto", 
        required=True
    )
    subtarea_ids = fields.One2many(
        'incidencias.subtareas', 
        'tarea_id', 
        string="Subtareas"
    )
    estado_id = fields.Many2one(
        'incidencias.estados', 
        string="Estado", 
        required=True
    )

class IncidenciasSubtareas(models.Model):
    _name = 'incidencias.subtareas'
    _description = 'Subtareas de la tarea'

    name = fields.Char(string="Nombre de la subtarea", required=True)
    tarea_id = fields.Many2one(
        'incidencias.tareas', 
        string="Tarea principal", 
        required=True
    )
    fecha_limite = fields.Date(string="Fecha límite")
    estado_id = fields.Many2one(
        'incidencias.estados', 
        string="Estado", 
        required=True
    )
    
class IncidenciasEstados(models.Model):
    _name = 'incidencias.estados'
    _description = 'Estados de tareas y subtareas'

    name = fields.Char(string="Nombre del estado", required=True)
    codigo = fields.Char(string="Código del estado", required=True)

