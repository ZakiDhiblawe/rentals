// Copyright (c) 2026, zaki dhiblaawe and contributors
// For license information, please see license.txt

frappe.ui.form.on("Vehicle", {
	refresh(frm) {

	},

    get_summary(frm) {
        frm.get_field("summary").$wrapper.append("<div class='text-center'><h1> here is your summary </h1> bla bla</div>");
    }
});
