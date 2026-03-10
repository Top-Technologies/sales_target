# -*- coding: utf-8 -*-
from odoo import fields, models


class SaleReport(models.Model):
    _inherit = 'sale.report'

    target_qty = fields.Float(
        string='Team Target Quantity',
        readonly=True,
        aggregator='avg',
        help="Monthly target quantity set on the sales team (averaged to avoid duplication when grouping).",
    )
    target_qty_uom_id = fields.Many2one(
        'uom.uom', string='Target UoM', readonly=True,
    )
    member_target_qty = fields.Float(
        string='Member Target Quantity',
        readonly=True,
        aggregator='avg',
        help="Individual monthly target quantity set for the salesperson in the team.",
    )
    regional_target_qty = fields.Float(
        string='Regional Target Quantity',
        readonly=True,
        aggregator='max',
        help="Target quantity of the parent/regional team.",
    )
    regional_team_id = fields.Many2one(
        'crm.team',
        string="Parent / Regional Team",
        readonly=True,
        help="The parent team if this is a sub-team, otherwise the team itself.",
    )
    team_id_hierarchical = fields.Many2one(
        'crm.team',
        compute='_compute_team_id_hierarchical',
        search='_search_team_id_hierarchical',
        string="Team (including sub-teams)",
    )
    team_tag_ids = fields.Many2many(
        'crm.tag',
        related='team_id.tag_ids',
        string="Team Tags",
        help="Tags assigned to the sales team.",
    )

    def _compute_team_id_hierarchical(self):
        for record in self:
            record.team_id_hierarchical = record.team_id

    def _search_team_id_hierarchical(self, operator, value):
        if operator in ['=', 'in', 'child_of']:
            return [('team_id', 'child_of', value)]
        return [('team_id', operator, value)]

    def _select_additional_fields(self):
        res = super()._select_additional_fields()
        res['target_qty'] = "ct.target_qty"
        res['target_qty_uom_id'] = "ct.target_qty_uom_id"
        res['member_target_qty'] = "COALESCE(ctm.target_qty, 0)"
        res['regional_team_id'] = "COALESCE(ct.parent_id, ct.id)"
        res['regional_target_qty'] = "regional_ct.target_qty"
        return res

    def _from_sale(self):
        return super()._from_sale() + """
            LEFT JOIN crm_team ct ON ct.id = s.team_id
            LEFT JOIN crm_team regional_ct ON regional_ct.id = COALESCE(ct.parent_id, ct.id)
            LEFT JOIN crm_team_member ctm
                ON ctm.crm_team_id = s.team_id
                AND ctm.user_id = s.user_id
                AND ctm.active = TRUE
        """

    def _group_by_sale(self):
        return super()._group_by_sale() + """,
            ct.target_qty,
            ct.target_qty_uom_id,
            ctm.target_qty,
            ct.parent_id,
            ct.id,
            regional_ct.target_qty"""
