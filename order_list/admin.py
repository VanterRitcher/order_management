from django.contrib import admin

from .models import OrderRecord


@admin.register(OrderRecord)
class OrderRecordAdmin(admin.ModelAdmin):
    list_display = (
        "sequence_2026",
        "seller_contract_no",
        "customer_contract_name",
        "customer_unit",
        "city",
        "project_group_manager",
        "delivery_completion_date",
        "initial_acceptance_date",
        "final_acceptance_date",
    )
    search_fields = (
        "seller_contract_no",
        "supervision_service_contract_no",
        "customer_contract_or_order_no",
        "customer_contract_name",
        "customer_unit",
        "unicom_contract_no",
        "unicom_project_no",
    )
    list_filter = (
        "city",
        "contract_attribute",
        "record_type",
        "certificate_type",
        "delivery_completion_date",
        "initial_acceptance_date",
        "certificate_transfer_date",
        "pms_initial_acceptance_date",
        "pms_final_acceptance_date",
    )
    list_per_page = 20

    fieldsets = (
        (
            "基础信息",
            {
                "fields": (
                    "sequence_2026",
                    "contract_involved",
                    "contract_attribute",
                    "city",
                    "record_type",
                    "operating_unit",
                )
            },
        ),
        (
            "合同与客户",
            {
                "fields": (
                    "seller_contract_no",
                    "supervision_service_contract_no",
                    "customer_contract_or_order_no",
                    "customer_unit",
                    "customer_contract_name",
                    "collection_ratio",
                    "unicom_contract_no",
                    "unicom_project_no",
                )
            },
        ),
        (
            "项目人员",
            {
                "fields": (
                    "outsourcing_unit",
                    "area_engineering_service_manager",
                    "network_representative",
                    "project_group_manager",
                )
            },
        ),
        (
            "到货阶段",
            {
                "fields": (
                    "delivery_completion_date",
                    "equipment_signing_date",
                    "arrival_task_assigned_date",
                    "arrival_task_fee_flag",
                    "arrival_certificate_date",
                    "arrival_certificate_return_notes",
                    "arrival_forecast",
                    "arrival_proof_progress",
                    "arrival_task_alert",
                    "arrival_processing_cycle",
                    "arrival_weekly_report_1",
                    "arrival_weekly_report_2",
                    "arrival_weekly_report_match_1",
                    "arrival_weekly_report_match_2",
                )
            },
        ),
        (
            "初验阶段",
            {
                "fields": (
                    "initial_acceptance_assessment_month",
                    "followup_initial_acceptance_assessment_month",
                    "initial_acceptance_date",
                    "initial_acceptance_certificate_return_notes",
                    "initial_acceptance_forecast",
                    "initial_acceptance_difficulty_plan",
                    "initial_acceptance_expected_completion_month",
                    "initial_acceptance_oa_or_approval",
                    "initial_acceptance_task_alert",
                    "initial_acceptance_processing_cycle",
                    "initial_acceptance_weekly_report_1",
                    "initial_acceptance_weekly_report_2",
                    "initial_acceptance_weekly_report_match_1",
                    "initial_acceptance_weekly_report_match_2",
                )
            },
        ),
        (
            "终验阶段",
            {
                "fields": (
                    "final_acceptance_assessment_month",
                    "followup_final_acceptance_assessment_month",
                    "final_acceptance_date",
                    "final_acceptance_certificate_return_notes",
                    "final_acceptance_forecast",
                    "final_acceptance_difficulty_plan",
                    "final_acceptance_expected_completion_month",
                    "final_acceptance_oa_or_approval",
                    "final_acceptance_task_alert",
                    "final_acceptance_processing_cycle",
                    "final_acceptance_weekly_report_1",
                    "final_acceptance_weekly_report_2",
                    "final_acceptance_weekly_report_match_1",
                    "final_acceptance_weekly_report_match_2",
                )
            },
        ),
        (
            "证书与PMS",
            {
                "fields": (
                    "certificate_type",
                    "certificate_transfer_date",
                    "pms_initial_acceptance_date",
                    "pms_final_acceptance_date",
                )
            },
        ),
        (
            "金额与比例",
            {
                "fields": (
                    "wms_kucun_amount",
                    "latest_overdue_kucun_amount",
                    "completed_collection_ratio_equipment",
                    "completed_collection_ratio_service",
                    "equipment_contract_invoice_ratio",
                    "service_contract_invoice_ratio",
                )
            },
        ),
        (
            "超期与告警",
            {
                "fields": (
                    "income_cycle_alert",
                    "noc_work_order_alert_contract",
                    "high_arrears_contract",
                    "overdue_arrival_payment",
                    "overdue_initial_acceptance_payment",
                    "overdue_final_acceptance_payment",
                    "overdue_arrival_payment_group_manager",
                    "overdue_initial_acceptance_payment_group_manager",
                    "overdue_final_acceptance_payment_group_manager",
                    "overdue_initial_equipment_contract",
                    "overdue_initial_supervision_service_contract",
                    "overdue_final_equipment_contract",
                    "overdue_final_supervision_service_contract",
                    "overdue_initial_group_manager_equipment_contract",
                    "overdue_initial_group_manager_supervision_service_contract",
                    "overdue_final_group_manager_equipment_contract",
                    "overdue_final_group_manager_supervision_service_contract",
                )
            },
        ),
    )
