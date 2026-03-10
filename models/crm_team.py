# -*- coding: utf-8 -*-
from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class CrmTeam(models.Model):
    _inherit = 'crm.team'
    _parent_name = 'parent_id'
    _parent_store = True

    # ── hierarchy ──
    parent_id = fields.Many2one(
        'crm.team', string='Parent Team', index=True, ondelete='restrict',
        help="Regional or higher-level team that this team belongs to.",
    )
    parent_path = fields.Char(index=True, unaccent=False)
    child_ids = fields.One2many(
        'crm.team', 'parent_id', string='Sub Teams',
        help="Sub-regional teams under this team.",
    )

    tag_ids = fields.Many2many(
        'crm.tag', string='Tags',
        help="Tags to categorize this team."
    )

    # ── target ──
    target_qty = fields.Float(
        string='Target Quantity',
        help="Total target quantity for this sales team per month. "
             "All salespersons in the team contribute towards this target.",
    )
    target_qty_uom_id = fields.Many2one(
        'uom.uom',
        string='Target UoM',
        help="Unit of measure for the target quantity (e.g. Units, Kg, Litres).",
    )
    total_member_target_qty = fields.Float(
        string='Sum of Member Targets',
        compute='_compute_total_member_target_qty',
        store=True,
        help="Auto-computed sum of individual salesperson targets in this team.",
    )

    # ── constraints ──
    _sql_constraints = [
        ('parent_not_self', 'CHECK(parent_id != id)',
         'A sales team cannot be its own parent!'),
    ]

    @api.constrains('parent_id')
    def _check_parent_id(self):
        if not self._check_recursion():
            raise ValidationError(_('Error! You cannot create recursive sales teams.'))

    # ── computes ──
    @api.depends('crm_team_member_ids.target_qty')
    def _compute_total_member_target_qty(self):
        for team in self:
            team.total_member_target_qty = sum(
                team.crm_team_member_ids.mapped('target_qty')
            )
