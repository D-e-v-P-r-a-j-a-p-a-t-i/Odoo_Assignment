/* @odoo-module */

import { messageActionsRegistry } from "@mail/core/common/message_actions";
import { useService } from "@web/core/utils/hooks";
import { useComponent } from "@odoo/owl";
import { _t } from "@web/core/l10n/translation";
import { toRaw } from "@odoo/owl";
import { user } from "@web/core/user";

messageActionsRegistry.remove("delete");

if (user.isAdmin) {
    messageActionsRegistry.add("delete", {
        condition: (component) => component.props.message.editable,
        btnClass: "text-danger",
        icon: "fa fa-trash",
        title: _t("Delete"),
        onClick: async (component) => {

            const message = toRaw(component.message);
            const actionService = component.env.services.action;

            await actionService.doAction({
                type: "ir.actions.act_window",
                name: _t("Delete Log Note"),
                res_model: "log.note.delete.reason.wizard",
                views: [[false, "form"]],
                target: "new",
                context: {
                    default_message_id: message.id,
                },
            });
        },

        setup() {
            const component = useComponent();
            component.action = useService("action");
        },

        sequence: 90,
    });
}