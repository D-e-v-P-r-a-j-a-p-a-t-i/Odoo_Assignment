from odoo import models, fields, api
from odoo.exceptions import UserError


class LogNoteDeleteReason(models.Model):
    _name = "log.note.delete.reason"
    _description = "Log Note Delete Reason"
    _order = "create_date desc"

    message_id = fields.Many2one("mail.message", string="Message", readonly=True)
    old_message = fields.Html(string="Original Message", required=True)
    author_id = fields.Many2one("res.partner", string="Author", readonly=True)
    deleted_by = fields.Many2one("res.users", string="Deleted By", default=lambda self: self.env.user, readonly=True)
    deleted_on = fields.Datetime(string="Deleted On", default=fields.Datetime.now, readonly=True)
    reason = fields.Text(string="Reason", required=True)
    model = fields.Char(string='Model')
    res_id = fields.Many2oneReference('Related Document ID', model_field='model')

    def action_open_related_record(self):
        self.ensure_one()
        if not self.model or not self.res_id:
            raise UserError("No related document found.")

        return {
            "type": "ir.actions.act_window",
            "name": "Open Related Document",
            "res_model": self.model,
            "res_id": self.res_id,
            "view_mode": "form",
            "target": "current",
        }