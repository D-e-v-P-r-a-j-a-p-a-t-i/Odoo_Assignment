from odoo import models, fields, api


class LogNoteDeleteReasonWizard(models.TransientModel):
    _name = "log.note.delete.reason.wizard"
    _description = "Delete Log Note Reason Wizard"

    reason = fields.Text(string="Reason for deletion", required=True)
    message_id = fields.Many2one("mail.message", string="Message")

    def action_confirm_delete(self):
        self.env["log.note.delete.reason"].create({
            "message_id": self.message_id.id,
            "reason": self.reason,
            "model": self.message_id.model,
            "res_id": self.message_id.res_id,
            "author_id": self.message_id.author_id.id,
            "old_message": self.message_id.body or 'no msg',
        })

        if self.message_id:
            self.message_id.unlink()
        return {
            "type": "ir.actions.client",
            "tag": "reload",
        }
