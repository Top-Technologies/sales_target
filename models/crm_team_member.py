# -*- coding: utf-8 -*-
from odoo import api, fields, models


class CrmTeamMember(models.Model):
    _inherit = 'crm.team.member'

    target_qty = fields.Float(
        string='Target Quantity',
        help="Individual target quantity for this salesperson in this team (per month).",
    )
    target_qty_uom_id = fields.Many2one(
        'uom.uom',
        string='Target UoM',
        compute='_compute_target_qty_uom_id',
        store=True, readonly=False,
        help="Unit of measure for the target. Defaults to the team's Target UoM.",
    )

    @api.depends('crm_team_id.target_qty_uom_id')
    def _compute_target_qty_uom_id(self):
        for member in self:
            if not member.target_qty_uom_id and member.crm_team_id.target_qty_uom_id:
                member.target_qty_uom_id = member.crm_team_id.target_qty_uom_id
