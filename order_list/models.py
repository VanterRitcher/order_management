from django.db import models


class OrderRecord(models.Model):
    sequence_2026 = models.IntegerField("2026新序号", null=True, blank=True)
    contract_involved = models.CharField("合同涉及", max_length=255, blank=True)
    contract_attribute = models.CharField("合同属性", max_length=255, blank=True)
    city = models.CharField("地市", max_length=100, blank=True)
    seller_contract_no = models.CharField("卖方合同号", max_length=255, blank=True)
    supervision_service_contract_no = models.CharField("督导服务合同编号", max_length=255, blank=True)
    customer_contract_or_order_no = models.CharField("客户合同号或订单号", max_length=255, blank=True)
    customer_unit = models.CharField("客户单位", max_length=255, blank=True)
    customer_contract_name = models.CharField("客户合同名称", max_length=255, blank=True)
    collection_ratio = models.CharField("收款比例", max_length=100, blank=True)
    outsourcing_unit = models.CharField("外包单位", max_length=255, blank=True)
    area_engineering_service_manager = models.CharField("片区工程服务经理", max_length=100, blank=True)
    network_representative = models.CharField("网络代表", max_length=100, blank=True)
    project_group_manager = models.CharField("项目群经理", max_length=100, blank=True)
    delivery_completion_date = models.DateField("发货完成日期", null=True, blank=True)
    equipment_signing_date = models.DateField("设备签收时间", null=True, blank=True)
    arrival_task_assigned_date = models.DateField("到货任务下达时间", null=True, blank=True)
    arrival_task_fee_flag = models.CharField(
        "移动到货任务-是否有督导费或运输费", max_length=255, blank=True
    )
    arrival_certificate_date = models.DateField("到货证书日期", null=True, blank=True)
    arrival_certificate_return_notes = models.TextField(
        "到货证书返回时间及收款特殊说明", blank=True
    )
    arrival_forecast = models.CharField("到货预测", max_length=255, blank=True)
    arrival_proof_progress = models.CharField("到货证明当前办理进展", max_length=255, blank=True)
    arrival_task_alert = models.CharField("【收入周期告警】-到货任务", max_length=255, blank=True)
    arrival_processing_cycle = models.IntegerField("到货办理周期（截止当天）", null=True, blank=True)
    wms_kucun_amount = models.FloatField("WMS_kucun金额", null=True, blank=True)
    latest_overdue_kucun_amount = models.FloatField("最新超期kucun金额", null=True, blank=True)
    initial_acceptance_assessment_month = models.CharField("初验考核月份", max_length=100, blank=True)
    followup_initial_acceptance_assessment_month = models.CharField(
        "后续初验考核月份", max_length=100, blank=True
    )
    initial_acceptance_date = models.DateField("初验日期", null=True, blank=True)
    initial_acceptance_certificate_return_notes = models.TextField(
        "初验证书返回时间及收款特殊说明", blank=True
    )
    initial_acceptance_forecast = models.CharField("初验预测", max_length=255, blank=True)
    initial_acceptance_difficulty_plan = models.TextField(
        "困难及推动计划（规模-完工数量-需要的协助）", blank=True
    )
    initial_acceptance_expected_completion_month = models.CharField(
        "预计完成月份", max_length=100, blank=True
    )
    initial_acceptance_oa_or_approval = models.CharField(
        "是否有初验OA或批复", max_length=100, blank=True
    )
    initial_acceptance_task_alert = models.CharField(
        "【收入周期告警】-初验任务 超期初验任务", max_length=255, blank=True
    )
    initial_acceptance_processing_cycle = models.FloatField(
        "初验办理周期（截止当天）", null=True, blank=True
    )
    final_acceptance_assessment_month = models.CharField("终验考核月份", max_length=100, blank=True)
    followup_final_acceptance_assessment_month = models.CharField(
        "后续终验考核月份", max_length=100, blank=True
    )
    final_acceptance_date = models.CharField("终验日期", max_length=100, blank=True)
    final_acceptance_certificate_return_notes = models.TextField(
        "终验证书返回时间及收款特殊说明", blank=True
    )
    final_acceptance_forecast = models.CharField("终验预测", max_length=255, blank=True)
    final_acceptance_difficulty_plan = models.TextField(
        "困难及推动计划（规模-完工数量-需要的协助）", blank=True
    )
    final_acceptance_expected_completion_month = models.CharField(
        "预计完成月份", max_length=100, blank=True
    )
    final_acceptance_oa_or_approval = models.CharField(
        "是否有终验OA或批复", max_length=100, blank=True
    )
    final_acceptance_task_alert = models.CharField(
        "【收入周期告警】-终验任务_超期终验任务", max_length=255, blank=True
    )
    final_acceptance_processing_cycle = models.FloatField(
        "终验办理周期（截止当天）", null=True, blank=True
    )
    income_cycle_alert = models.CharField("【收入周期告警】", max_length=255, blank=True)
    noc_work_order_alert_contract = models.CharField("健总NOC工单告警合同", max_length=255, blank=True)
    high_arrears_contract = models.CharField("高欠合同", max_length=255, blank=True)
    certificate_type = models.CharField("证书类型", max_length=100, blank=True)
    completed_collection_ratio_equipment = models.CharField(
        "已完成收款比例-设备合同", max_length=50, blank=True
    )
    completed_collection_ratio_service = models.CharField(
        "已完成收款比例-服务合同", max_length=50, blank=True
    )
    equipment_contract_invoice_ratio = models.CharField(
        "设备合同号开票比例", max_length=50, blank=True
    )
    service_contract_invoice_ratio = models.CharField(
        "服务合同编号开票比例", max_length=50, blank=True
    )
    certificate_transfer_date = models.DateField("转交的证书日期", null=True, blank=True)
    pms_initial_acceptance_date = models.DateField("PMS3.0初验日期", null=True, blank=True)
    pms_final_acceptance_date = models.DateField("PMS3.0终验日期", null=True, blank=True)
    record_type = models.CharField("类型", max_length=100, blank=True)
    unicom_contract_no = models.CharField("联通合同号", max_length=255, blank=True)
    unicom_project_no = models.CharField("联通项目编号", max_length=255, blank=True)
    operating_unit = models.CharField("经营单位", max_length=255, blank=True)
    overdue_arrival_payment = models.FloatField("超期到货款（3个月以上）", null=True, blank=True)
    overdue_initial_acceptance_payment = models.FloatField(
        "超期初验款（9个月以上）", null=True, blank=True
    )
    overdue_final_acceptance_payment = models.FloatField(
        "超期终验款（15个月以上）", null=True, blank=True
    )
    overdue_arrival_payment_group_manager = models.FloatField(
        "超期到货款（3个月以上）群经理", null=True, blank=True
    )
    overdue_initial_acceptance_payment_group_manager = models.FloatField(
        "超期初验款（9个月以上）群经理", null=True, blank=True
    )
    overdue_final_acceptance_payment_group_manager = models.FloatField(
        "超期终验款（15个月以上）群经理", null=True, blank=True
    )
    arrival_weekly_report_1 = models.CharField("到货周报1", max_length=255, blank=True)
    arrival_weekly_report_2 = models.CharField("到货周报2", max_length=255, blank=True)
    arrival_weekly_report_match_1 = models.CharField("到货周报匹配1", max_length=255, blank=True)
    arrival_weekly_report_match_2 = models.CharField("到货周报匹配2", max_length=255, blank=True)
    initial_acceptance_weekly_report_1 = models.CharField("初验周报1", max_length=255, blank=True)
    initial_acceptance_weekly_report_2 = models.CharField("初验周报2", max_length=255, blank=True)
    initial_acceptance_weekly_report_match_1 = models.CharField("初验周报匹配1", max_length=255, blank=True)
    initial_acceptance_weekly_report_match_2 = models.CharField("初验周报匹配2", max_length=255, blank=True)
    final_acceptance_weekly_report_1 = models.CharField("终验周报1", max_length=255, blank=True)
    final_acceptance_weekly_report_2 = models.CharField("终验周报2", max_length=255, blank=True)
    final_acceptance_weekly_report_match_1 = models.CharField("终验周报匹配1", max_length=255, blank=True)
    final_acceptance_weekly_report_match_2 = models.CharField("终验周报匹配2", max_length=255, blank=True)
    overdue_initial_equipment_contract = models.CharField(
        "超期初验款（9个月以上）设备合同", max_length=255, blank=True
    )
    overdue_initial_supervision_service_contract = models.CharField(
        "超期初验款（9个月以上）督导服务合同", max_length=255, blank=True
    )
    overdue_final_equipment_contract = models.CharField(
        "超期终验款（15个月以上）设备合同", max_length=255, blank=True
    )
    overdue_final_supervision_service_contract = models.CharField(
        "超期终验款（15个月以上）督导服务合同", max_length=255, blank=True
    )
    overdue_initial_group_manager_equipment_contract = models.CharField(
        "超期初验款（9个月以上）群经理设备合同", max_length=255, blank=True
    )
    overdue_initial_group_manager_supervision_service_contract = models.CharField(
        "超期初验款（9个月以上）群经理督导服务合同", max_length=255, blank=True
    )
    overdue_final_group_manager_equipment_contract = models.CharField(
        "超期终验款（15个月以上）群经理设备合同", max_length=255, blank=True
    )
    overdue_final_group_manager_supervision_service_contract = models.CharField(
        "超期终验款（15个月以上）群经理督导服务合同", max_length=255, blank=True
    )

    class Meta:
        verbose_name = "订单台账"
        verbose_name_plural = "订单台账"

    def __str__(self):
        return self.customer_contract_name or self.seller_contract_no or f"记录 {self.pk}"
