"""مولّد تلقائياً — مكتبة yarn_api_client لـ APL.

مكتبة yarn_api_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yarn_api_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YARN_API_CLIENT_FUNCS = {
    "يارن_ابي_كلينت_أساس_أساس_يارن_API": "yarn_api_client.base.BaseYarnAPI",
    "يارن_ابي_كلينت_أساس_أساس_يارن_API_ريكويست": "yarn_api_client.base.BaseYarnAPI.request",
    "يارن_ابي_كلينت_أساس_أساس_يارن_API_كونستروكت_باراميتيرس": "yarn_api_client.base.BaseYarnAPI.construct_parameters",
    "يارن_ابي_كلينت_أساس_جلب_لوجير": "yarn_api_client.base.get_logger",
    "يارن_ابي_كلينت_أساس_ريسبونس": "yarn_api_client.base.Response",
    "يارن_ابي_كلينت_أساس_وري": "yarn_api_client.base.Uri",
    "يارن_ابي_كلينت_أساس_وري_إلى_ورل": "yarn_api_client.base.Uri.to_url",
    "يارن_ابي_كلينت_ابليكاتيون_ماستير_ابليكاتيون_ماستير": "yarn_api_client.application_master.ApplicationMaster",
    "يارن_ابي_كلينت_ابليكاتيون_ماستير_ابليكاتيون_ماستير_ابليكاتيون_ينفورماتيون": "yarn_api_client.application_master.ApplicationMaster.application_information",
    "يارن_ابي_كلينت_ابليكاتيون_ماستير_ابليكاتيون_ماستير_تاسك_كاونتيرس": "yarn_api_client.application_master.ApplicationMaster.task_counters",
    "يارن_ابي_كلينت_ابليكاتيون_ماستير_ابليكاتيون_ماستير_تاسك_محاولات": "yarn_api_client.application_master.ApplicationMaster.task_attempts",
    "يارن_ابي_كلينت_ابليكاتيون_ماستير_ابليكاتيون_ماستير_تاسك_محاولة": "yarn_api_client.application_master.ApplicationMaster.task_attempt",
    "يارن_ابي_كلينت_ابليكاتيون_ماستير_ابليكاتيون_ماستير_تاسك_محاولة_حالة": "yarn_api_client.application_master.ApplicationMaster.task_attempt_state",
    "يارن_ابي_كلينت_ابليكاتيون_ماستير_ابليكاتيون_ماستير_تاسك_محاولة_حالة_كيل": "yarn_api_client.application_master.ApplicationMaster.task_attempt_state_kill",
    "يارن_ابي_كلينت_ابليكاتيون_ماستير_ابليكاتيون_ماستير_تاسك_محاولة_كاونتيرس": "yarn_api_client.application_master.ApplicationMaster.task_attempt_counters",
    "يارن_ابي_كلينت_ابليكاتيون_ماستير_ابليكاتيون_ماستير_جوب": "yarn_api_client.application_master.ApplicationMaster.job",
    "يارن_ابي_كلينت_ابليكاتيون_ماستير_ابليكاتيون_ماستير_جوب_تاسك": "yarn_api_client.application_master.ApplicationMaster.job_task",
    "يارن_ابي_كلينت_ابليكاتيون_ماستير_ابليكاتيون_ماستير_جوب_تاسكس": "yarn_api_client.application_master.ApplicationMaster.job_tasks",
    "يارن_ابي_كلينت_ابليكاتيون_ماستير_ابليكاتيون_ماستير_جوب_كاونتيرس": "yarn_api_client.application_master.ApplicationMaster.job_counters",
    "يارن_ابي_كلينت_ابليكاتيون_ماستير_ابليكاتيون_ماستير_جوب_كونف": "yarn_api_client.application_master.ApplicationMaster.job_conf",
    "يارن_ابي_كلينت_ابليكاتيون_ماستير_ابليكاتيون_ماستير_جوب_محاولات": "yarn_api_client.application_master.ApplicationMaster.job_attempts",
    "يارن_ابي_كلينت_ابليكاتيون_ماستير_ابليكاتيون_ماستير_جوبس": "yarn_api_client.application_master.ApplicationMaster.jobs",
    "يارن_ابي_كلينت_اوث_سيمبل_اوث": "yarn_api_client.auth.SimpleAuth",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير": "yarn_api_client.resource_manager.ResourceManager",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_ابليكاتيون_اكتيفيتيس": "yarn_api_client.resource_manager.ResourceManager.application_activities",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_جلب_اكتيف_يندبوينت": "yarn_api_client.resource_manager.ResourceManager.get_active_endpoint",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_ستشيدولير_اكتيفيتيس": "yarn_api_client.resource_manager.ResourceManager.scheduler_activities",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_ابليكاتيون": "yarn_api_client.resource_manager.ResourceManager.cluster_application",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_ابليكاتيون_إحصاءات": "yarn_api_client.resource_manager.ResourceManager.cluster_application_statistics",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_ابليكاتيون_تيمياوتس": "yarn_api_client.resource_manager.ResourceManager.cluster_application_timeouts",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_ابليكاتيون_حالة": "yarn_api_client.resource_manager.ResourceManager.cluster_application_state",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_ابليكاتيون_كيل": "yarn_api_client.resource_manager.ResourceManager.cluster_application_kill",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_ابليكاتيون_محاولات": "yarn_api_client.resource_manager.ResourceManager.cluster_application_attempts",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_ابليكاتيون_محاولة_كونتينير_معلومات": "yarn_api_client.resource_manager.ResourceManager.cluster_application_attempt_container_info",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_ابليكاتيون_محاولة_كونتينيرس": "yarn_api_client.resource_manager.ResourceManager.cluster_application_attempt_containers",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_ابليكاتيون_محاولة_معلومات": "yarn_api_client.resource_manager.ResourceManager.cluster_application_attempt_info",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_ابليكاتيون_مهلة": "yarn_api_client.resource_manager.ResourceManager.cluster_application_timeout",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_ابليكاتيونس": "yarn_api_client.resource_manager.ResourceManager.cluster_applications",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_احذف_ريسيرفاتيون": "yarn_api_client.resource_manager.ResourceManager.cluster_delete_reservation",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_تشانج_ابليكاتيون_بريوريتي": "yarn_api_client.resource_manager.ResourceManager.cluster_change_application_priority",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_تشانج_ابليكاتيون_كويوي": "yarn_api_client.resource_manager.ResourceManager.cluster_change_application_queue",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_جديد_ابليكاتيون": "yarn_api_client.resource_manager.ResourceManager.cluster_new_application",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_جديد_ديليجاتيون_توكين": "yarn_api_client.resource_manager.ResourceManager.cluster_new_delegation_token",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_جديد_ريسيرفاتيون": "yarn_api_client.resource_manager.ResourceManager.cluster_new_reservation",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_جلب_ابليكاتيون_بريوريتي": "yarn_api_client.resource_manager.ResourceManager.cluster_get_application_priority",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_جلب_ابليكاتيون_كويوي": "yarn_api_client.resource_manager.ResourceManager.cluster_get_application_queue",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_حدّث_ابليكاتيون_مهلة": "yarn_api_client.resource_manager.ResourceManager.cluster_update_application_timeout",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_حدّث_ريسيرفاتيون": "yarn_api_client.resource_manager.ResourceManager.cluster_update_reservation",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_ريسيرفاتيونس": "yarn_api_client.resource_manager.ResourceManager.cluster_reservations",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_رينيو_ديليجاتيون_توكين": "yarn_api_client.resource_manager.ResourceManager.cluster_renew_delegation_token",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_ستشيدولير": "yarn_api_client.resource_manager.ResourceManager.cluster_scheduler",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_ستشيدولير_كونف_موتاتيون": "yarn_api_client.resource_manager.ResourceManager.cluster_scheduler_conf_mutation",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_ستشيدولير_كويوي": "yarn_api_client.resource_manager.ResourceManager.cluster_scheduler_queue",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_ستشيدولير_كويوي_افيلابيليتي": "yarn_api_client.resource_manager.ResourceManager.cluster_scheduler_queue_availability",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_سوبميت_ابليكاتيون": "yarn_api_client.resource_manager.ResourceManager.cluster_submit_application",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_سوبميت_ريسيرفاتيون": "yarn_api_client.resource_manager.ResourceManager.cluster_submit_reservation",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_كانسيل_ديليجاتيون_توكين": "yarn_api_client.resource_manager.ResourceManager.cluster_cancel_delegation_token",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_كونتينير_سيجنال": "yarn_api_client.resource_manager.ResourceManager.cluster_container_signal",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_كويوي_قسّم": "yarn_api_client.resource_manager.ResourceManager.cluster_queue_partition",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_موديفي_ستشيدولير_كونف_موتاتيون": "yarn_api_client.resource_manager.ResourceManager.cluster_modify_scheduler_conf_mutation",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_ميتريكس": "yarn_api_client.resource_manager.ResourceManager.cluster_metrics",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_نود": "yarn_api_client.resource_manager.ResourceManager.cluster_node",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_نود_حدّث_ريساورك": "yarn_api_client.resource_manager.ResourceManager.cluster_node_update_resource",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_نود_كونتينير_ميموري": "yarn_api_client.resource_manager.ResourceManager.cluster_node_container_memory",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_نوديس": "yarn_api_client.resource_manager.ResourceManager.cluster_nodes",
    "يارن_ابي_كلينت_ريساورك_ماناجير_ريساورك_ماناجير_كلوستير_ينفورماتيون": "yarn_api_client.resource_manager.ResourceManager.cluster_information",
    "يارن_ابي_كلينت_ريساورك_ماناجير_فاليدات_فينال_ابليكاتيون_ستاتوس": "yarn_api_client.resource_manager.validate_final_application_status",
    "يارن_ابي_كلينت_ريساورك_ماناجير_فاليدات_كلوستير_كونتينير_ستاتوس": "yarn_api_client.resource_manager.validate_cluster_container_status",
    "يارن_ابي_كلينت_ريساورك_ماناجير_فاليدات_يارن_ابليكاتيون_حالة": "yarn_api_client.resource_manager.validate_yarn_application_state",
    "يارن_ابي_كلينت_ريساورك_ماناجير_فاليدات_يارن_ابليكاتيون_ستاتيس": "yarn_api_client.resource_manager.validate_yarn_application_states",
    "يارن_ابي_كلينت_مين_بوبولات_ابليكاتيون_ماستير_ارجومينتس": "yarn_api_client.main.populate_application_master_arguments",
    "يارن_ابي_كلينت_مين_بوبولات_ريساورك_ماناجير_ارجومينتس": "yarn_api_client.main.populate_resource_manager_arguments",
    "يارن_ابي_كلينت_مين_بوبولات_نود_ماناجير_ارجومينتس": "yarn_api_client.main.populate_node_manager_arguments",
    "يارن_ابي_كلينت_مين_بوبولات_هيستوري_سيرفير_ارجومينتس": "yarn_api_client.main.populate_history_server_arguments",
    "يارن_ابي_كلينت_مين_جلب_بارسير": "yarn_api_client.main.get_parser",
    "يارن_ابي_كلينت_مين_مين": "yarn_api_client.main.main",
    "يارن_ابي_كلينت_نود_ماناجير_فاليدات_ابليكاتيون_حالة": "yarn_api_client.node_manager.validate_application_state",
    "يارن_ابي_كلينت_نود_ماناجير_نود_ماناجير": "yarn_api_client.node_manager.NodeManager",
    "يارن_ابي_كلينت_نود_ماناجير_نود_ماناجير_اوكسيلياري_سيرفيسيس": "yarn_api_client.node_manager.NodeManager.auxiliary_services",
    "يارن_ابي_كلينت_نود_ماناجير_نود_ماناجير_اوكسيلياري_سيرفيسيس_حدّث": "yarn_api_client.node_manager.NodeManager.auxiliary_services_update",
    "يارن_ابي_كلينت_نود_ماناجير_نود_ماناجير_نود_ابليكاتيون": "yarn_api_client.node_manager.NodeManager.node_application",
    "يارن_ابي_كلينت_نود_ماناجير_نود_ماناجير_نود_ابليكاتيونس": "yarn_api_client.node_manager.NodeManager.node_applications",
    "يارن_ابي_كلينت_نود_ماناجير_نود_ماناجير_نود_كونتينير": "yarn_api_client.node_manager.NodeManager.node_container",
    "يارن_ابي_كلينت_نود_ماناجير_نود_ماناجير_نود_كونتينيرس": "yarn_api_client.node_manager.NodeManager.node_containers",
    "يارن_ابي_كلينت_نود_ماناجير_نود_ماناجير_نود_ينفورماتيون": "yarn_api_client.node_manager.NodeManager.node_information",
    "يارن_ابي_كلينت_هادوب_كونف_بارس": "yarn_api_client.hadoop_conf.parse",
    "يارن_ابي_كلينت_هادوب_كونف_تشيك_هل_اكتيف_رم": "yarn_api_client.hadoop_conf.check_is_active_rm",
    "يارن_ابي_كلينت_هادوب_كونف_جلب_جوبهيستوري_يندبوينت": "yarn_api_client.hadoop_conf.get_jobhistory_endpoint",
    "يارن_ابي_كلينت_هادوب_كونف_جلب_ريساورك_ماناجير_يندبوينت": "yarn_api_client.hadoop_conf.get_resource_manager_endpoint",
    "يارن_ابي_كلينت_هادوب_كونف_جلب_نوديماناجير_يندبوينت": "yarn_api_client.hadoop_conf.get_nodemanager_endpoint",
    "يارن_ابي_كلينت_هادوب_كونف_جلب_ويبروكسي_يندبوينت": "yarn_api_client.hadoop_conf.get_webproxy_endpoint",
    "يارن_ابي_كلينت_هيستوري_سيرفير_هيستوري_سيرفير": "yarn_api_client.history_server.HistoryServer",
    "يارن_ابي_كلينت_هيستوري_سيرفير_هيستوري_سيرفير_ابليكاتيون_ينفورماتيون": "yarn_api_client.history_server.HistoryServer.application_information",
    "يارن_ابي_كلينت_هيستوري_سيرفير_هيستوري_سيرفير_تاسك_كاونتيرس": "yarn_api_client.history_server.HistoryServer.task_counters",
    "يارن_ابي_كلينت_هيستوري_سيرفير_هيستوري_سيرفير_تاسك_محاولات": "yarn_api_client.history_server.HistoryServer.task_attempts",
    "يارن_ابي_كلينت_هيستوري_سيرفير_هيستوري_سيرفير_تاسك_محاولة": "yarn_api_client.history_server.HistoryServer.task_attempt",
    "يارن_ابي_كلينت_هيستوري_سيرفير_هيستوري_سيرفير_تاسك_محاولة_كاونتيرس": "yarn_api_client.history_server.HistoryServer.task_attempt_counters",
    "يارن_ابي_كلينت_هيستوري_سيرفير_هيستوري_سيرفير_جوب": "yarn_api_client.history_server.HistoryServer.job",
    "يارن_ابي_كلينت_هيستوري_سيرفير_هيستوري_سيرفير_جوب_تاسك": "yarn_api_client.history_server.HistoryServer.job_task",
    "يارن_ابي_كلينت_هيستوري_سيرفير_هيستوري_سيرفير_جوب_تاسكس": "yarn_api_client.history_server.HistoryServer.job_tasks",
    "يارن_ابي_كلينت_هيستوري_سيرفير_هيستوري_سيرفير_جوب_كاونتيرس": "yarn_api_client.history_server.HistoryServer.job_counters",
    "يارن_ابي_كلينت_هيستوري_سيرفير_هيستوري_سيرفير_جوب_كونف": "yarn_api_client.history_server.HistoryServer.job_conf",
    "يارن_ابي_كلينت_هيستوري_سيرفير_هيستوري_سيرفير_جوب_محاولات": "yarn_api_client.history_server.HistoryServer.job_attempts",
    "يارن_ابي_كلينت_هيستوري_سيرفير_هيستوري_سيرفير_جوبس": "yarn_api_client.history_server.HistoryServer.jobs",
    "يارن_ابي_كلينت_يرورس_API_خطأ": "yarn_api_client.errors.APIError",
    "يارن_ابي_كلينت_يرورس_كونفيجوراتيون_خطأ": "yarn_api_client.errors.ConfigurationError",
    "يارن_ابي_كلينت_يرورس_يليجال_ارجومينت_خطأ": "yarn_api_client.errors.IllegalArgumentError",
}

YARN_API_CLIENT_CONSTS = {
    "يارن_ابي_كلينت_ريساورك_ماناجير_CONF_DIR": "yarn_api_client.resource_manager.CONF_DIR",
    "يارن_ابي_كلينت_كونستانتس_ERROR": "yarn_api_client.constants.ERROR",
    "يارن_ابي_كلينت_كونستانتس_FAIL_ABORT": "yarn_api_client.constants.FAIL_ABORT",
    "يارن_ابي_كلينت_كونستانتس_FAIL_WAIT": "yarn_api_client.constants.FAIL_WAIT",
    "يارن_ابي_كلينت_كونستانتس_KILL_ABORT": "yarn_api_client.constants.KILL_ABORT",
    "يارن_ابي_كلينت_كونستانتس_KILL_WAIT": "yarn_api_client.constants.KILL_WAIT",
    "يارن_ابي_كلينت_كونستانتس_NEW": "yarn_api_client.constants.NEW",
    "يارن_ابي_كلينت_كونستانتس_NEW_سافينج": "yarn_api_client.constants.NEW_SAVING",
    "يارن_ابي_كلينت_كونستانتس_SETUP": "yarn_api_client.constants.SETUP",
    "يارن_ابي_كلينت_كونستانتس_ابليكاتيون_ريساورسيس_كلينينجوب": "yarn_api_client.constants.APPLICATION_RESOURCES_CLEANINGUP",
    "يارن_ابي_كلينت_كونستانتس_اكسيبتيد": "yarn_api_client.constants.ACCEPTED",
    "يارن_ابي_كلينت_كونستانتس_اوتبوت_ثريد_DUMP": "yarn_api_client.constants.OUTPUT_THREAD_DUMP",
    "يارن_ابي_كلينت_كونستانتس_جراسيفول_شوتدون": "yarn_api_client.constants.GRACEFUL_SHUTDOWN",
    "يارن_ابي_كلينت_كونستانتس_رونينج": "yarn_api_client.constants.RUNNING",
    "يارن_ابي_كلينت_كونستانتس_ريبوت": "yarn_api_client.constants.REBOOT",
    "يارن_ابي_كلينت_كونستانتس_سوبميتيد": "yarn_api_client.constants.SUBMITTED",
    "يارن_ابي_كلينت_كونستانتس_سوكسيديد": "yarn_api_client.constants.SUCCEEDED",
    "يارن_ابي_كلينت_كونستانتس_فورسيفول_شوتدون": "yarn_api_client.constants.FORCEFUL_SHUTDOWN",
    "يارن_ابي_كلينت_كونستانتس_فيليد": "yarn_api_client.constants.FAILED",
    "يارن_ابي_كلينت_كونستانتس_فينيشيد": "yarn_api_client.constants.FINISHED",
    "يارن_ابي_كلينت_كونستانتس_فينيشينج_كونتينيرس_WAIT": "yarn_api_client.constants.FINISHING_CONTAINERS_WAIT",
    "يارن_ابي_كلينت_كونستانتس_كوميتينج": "yarn_api_client.constants.COMMITTING",
    "يارن_ابي_كلينت_كونستانتس_كيليد": "yarn_api_client.constants.KILLED",
    "يارن_ابي_كلينت_كونستانتس_ونديفينيد": "yarn_api_client.constants.UNDEFINED",
    "يارن_ابي_كلينت_كونستانتس_ينيتيد": "yarn_api_client.constants.INITED",
    "يارن_ابي_كلينت_كونستانتس_ينيتينج": "yarn_api_client.constants.INITING",
    "يارن_ابي_كلينت_هادوب_كونف_CONF_DIR": "yarn_api_client.hadoop_conf.CONF_DIR",
}

IMPORT_MODULES = ['yarn_api_client', 'yarn_api_client.application_master', 'yarn_api_client.auth', 'yarn_api_client.base', 'yarn_api_client.constants', 'yarn_api_client.errors', 'yarn_api_client.hadoop_conf', 'yarn_api_client.history_server', 'yarn_api_client.main', 'yarn_api_client.node_manager', 'yarn_api_client.resource_manager']
IMPORT_CHECK = r"(?<![\w.])(?:yarn_api_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YARN_API_CLIENT_HELP = [
    "# yarn_api_client - مكتبة yarn_api_client للغة APL",
]

_YARN_API_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yarn_api_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YARN_API_CLIENT_CONSTS:
        return YARN_API_CLIENT_CONSTS[word]
    if word in YARN_API_CLIENT_FUNCS:
        return YARN_API_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YARN_API_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YARN_API_CLIENT_TOKEN.sub(_yarn_api_client_replace, text)
