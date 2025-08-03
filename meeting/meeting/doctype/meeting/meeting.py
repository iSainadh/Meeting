# Copyright (c) 2025, Sainadh and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document

class Meeting(Document):
	def validate(self):
		found = []
		for attendee in self.attendees:
			if attendee.user in found:
				frappe.throw(_("Attendee {0} entered already").format(attendee.user))

			found.append(attendee.user)