// Copyright (c) 2026, zaki dhiblaawe and contributors
// For license information, please see license.txt

frappe.ui.form.on("Ride Order", {
    onload(frm) {
        console.log("Ride Order form loaded");
    },

    setup(frm) {
        console.log("Ride Order form setup");
    },

    refresh(frm) {

        console.log("Ride Order form refreshed");

        if (frm.doc.status === 'New') {
            cur_frm.add_custom_button('Accept', () => {
                frm.set_value('status', 'Accepted');
                frm.save();
                frappe.show_alert('Ride Order Accepted')
            });
        }
    },
});
