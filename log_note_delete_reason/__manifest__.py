{
    "name": "Restrict Delete Log Notes",
    "version": "18.0.0.1",
    "summary": "Restrict users from deleting log notes in Odoo",
    "depends": ["mail", "web"],
    'data': [
        'security/ir.model.access.csv',
        'views/log_note_delete_reason_views.xml',
        'views/log_note_delete_reason_wizard_views.xml',
    ],
    "assets": {
        "web.assets_backend": [
            "log_note_delete_reason/static/src/js/remove_message_delete.js",
        ],
    },
    "installable": True,
    "application": True,
    "license": "LGPL-3",
}
