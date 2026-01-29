from odoo import api, fields, models

class TaskCalendarFilters(models.Model):
    _name = 'task.filters'
    _description = 'Task Calendar Filters'

    user_id = fields.Many2one('res.users', 'Viewer', required=True, default=lambda self: self.env.user)
    assignee_id = fields.Many2one('res.users', 'Assignee', required=True)
    active = fields.Boolean('Active', default=True)
    assignee_checked = fields.Boolean('Checked', default=True)

    _sql_constraints = [
        ('user_assignee_unique', 'UNIQUE(user_id, assignee_id)', 'Duplicate filter entries for the same assignee are not allowed.')
    ]

