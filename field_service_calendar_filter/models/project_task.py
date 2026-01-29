from odoo import api, fields, models


class Task(models.Model):
    _inherit = 'project.task'

    assignee_id = fields.Many2one('res.users', string='Assignee', index=True)