// Copyright (c) 2026, zaki dhiblaawe and contributors
// For license information, please see license.txt

frappe.ui.form.on("Ride Booking", {
	refresh(frm) {

        // get stard rate from rental settings single doc signle value 
        let starndard_rate = frappe.db.get_single_value('Rentals Settings', 'standard_rate').then(rate => {
            frm.set_value('rate', rate);
        });

	},

    rate(frm) {
        frm.trigger("update_total");
    },

    update_total(frm) {
        let total_distance = 0;
        for (let item of frm.doc.items) {
            total_distance += item.distance || 0;
        }

        const total_amount = total_distance * frm.doc.rate;
        frm.set_value('total_amount', total_amount);
    }
});

frappe.ui.form.on("Ride Booking Item", {
    refresh(frm) {
        console.log("Ride Booking Item form refreshed");

    },

    distance(frm, cdt, cdn) {
        frm.trigger("update_total");
    },

    items_remove(frm, cdt, cdn) {
        frm.trigger("update_total");
    }
});