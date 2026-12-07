"""مولّد تلقائياً — مكتبة ceviche لـ APL.

مكتبة ceviche للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ceviche، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CEVICHE_FUNCS = {
    "سيفيتش_بريميتيفيس_جراد_سب_سولف_ب_اعكس": "ceviche.primitives.grad_sp_solve_b_reverse",
    "سيفيتش_بريميتيفيس_جراد_سب_سولف_ب_فوروارد": "ceviche.primitives.grad_sp_solve_b_forward",
    "سيفيتش_بريميتيفيس_جراد_سب_سولف_نل_ب": "ceviche.primitives.grad_sp_solve_nl_b",
    "سيفيتش_بريميتيفيس_جراد_سب_سولف_نل_باراميتيرس": "ceviche.primitives.grad_sp_solve_nl_parameters",
    "سيفيتش_بريميتيفيس_جراد_سب_سولف_ينتريس_اعكس": "ceviche.primitives.grad_sp_solve_entries_reverse",
    "سيفيتش_بريميتيفيس_جراد_سب_سولف_ينتريس_فوروارد": "ceviche.primitives.grad_sp_solve_entries_forward",
    "سيفيتش_بريميتيفيس_جراد_سب_مولت_كس_اعكس": "ceviche.primitives.grad_sp_mult_x_reverse",
    "سيفيتش_بريميتيفيس_جراد_سب_مولت_كس_فوروارد": "ceviche.primitives.grad_sp_mult_x_forward",
    "سيفيتش_بريميتيفيس_جراد_سب_مولت_ينتريس_اعكس": "ceviche.primitives.grad_sp_mult_entries_reverse",
    "سيفيتش_بريميتيفيس_جراد_سب_مولت_ينتريس_فوروارد": "ceviche.primitives.grad_sp_mult_entries_forward",
    "سيفيتش_بريميتيفيس_جراد_سبسب_مولت_ينتريس_ا_اعكس": "ceviche.primitives.grad_spsp_mult_entries_a_reverse",
    "سيفيتش_بريميتيفيس_جراد_سبسب_مولت_ينتريس_ا_فوروارد": "ceviche.primitives.grad_spsp_mult_entries_a_forward",
    "سيفيتش_بريميتيفيس_جراد_سبسب_مولت_ينتريس_كس_اعكس": "ceviche.primitives.grad_spsp_mult_entries_x_reverse",
    "سيفيتش_بريميتيفيس_جراد_سبسب_مولت_ينتريس_كس_فوروارد": "ceviche.primitives.grad_spsp_mult_entries_x_forward",
    "سيفيتش_بريميتيفيس_سب_سولف_نل": "ceviche.primitives.sp_solve_nl",
    "سيفيتش_جاكوبيانس_جاكوبيان": "ceviche.jacobians.jacobian",
    "سيفيتش_ديريفاتيفيس_إنشاء_S_ماتريسيس": "ceviche.derivatives.create_S_matrices",
    "سيفيتش_ديريفاتيفيس_إنشاء_دوس": "ceviche.derivatives.createDws",
    "سيفيتش_ديريفاتيفيس_إنشاء_سفاكتور": "ceviche.derivatives.create_sfactor",
    "سيفيتش_ديريفاتيفيس_إنشاء_سفاكتور_ب": "ceviche.derivatives.create_sfactor_b",
    "سيفيتش_ديريفاتيفيس_إنشاء_سفاكتور_ف": "ceviche.derivatives.create_sfactor_f",
    "سيفيتش_ديريفاتيفيس_س_قيمة": "ceviche.derivatives.s_value",
    "سيفيتش_ديريفاتيفيس_سيج_و": "ceviche.derivatives.sig_w",
    "سيفيتش_ديريفاتيفيس_كورل_E": "ceviche.derivatives.curl_E",
    "سيفيتش_ديريفاتيفيس_كورل_H": "ceviche.derivatives.curl_H",
    "سيفيتش_ديريفاتيفيس_كومبوت_ديريفاتيف_ماتريسيس": "ceviche.derivatives.compute_derivative_matrices",
    "سيفيتش_ديريفاتيفيس_ماك_دكسب": "ceviche.derivatives.make_Dxb",
    "سيفيتش_ديريفاتيفيس_ماك_دكسف": "ceviche.derivatives.make_Dxf",
    "سيفيتش_ديريفاتيفيس_ماك_ديب": "ceviche.derivatives.make_Dyb",
    "سيفيتش_ديريفاتيفيس_ماك_ديف": "ceviche.derivatives.make_Dyf",
    "سيفيتش_ساورسيس_ب_TFSF": "ceviche.sources.b_TFSF",
    "سيفيتش_ساورسيس_كومبوت_Q": "ceviche.sources.compute_Q",
    "سيفيتش_ساورسيس_كومبوت_ف": "ceviche.sources.compute_f",
    "سيفيتش_سولفيرس_سولف_لينير": "ceviche.solvers.solve_linear",
    "سيفيتش_فدفد_فدفد": "ceviche.fdfd.fdfd",
    "سيفيتش_فدفد_فدفد_3_د": "ceviche.fdfd.fdfd_3d",
    "سيفيتش_فدفد_فدفد_سولف": "ceviche.fdfd.fdfd.solve",
    "سيفيتش_فدفد_فدفد_مف_يز": "ceviche.fdfd.fdfd_mf_ez",
    "سيفيتش_فدفد_فدفد_مف_يز_سولف": "ceviche.fdfd.fdfd_mf_ez.solve",
    "سيفيتش_فدفد_فدفد_هز": "ceviche.fdfd.fdfd_hz",
    "سيفيتش_فدفد_فدفد_يز": "ceviche.fdfd.fdfd_ez",
    "سيفيتش_فيز_ابس": "ceviche.viz.abs",
    "سيفيتش_فيز_ريل": "ceviche.viz.real",
    "سيفيتش_موديس_أدرج_نمط": "ceviche.modes.insert_mode",
    "سيفيتش_موديس_جلب_موديس": "ceviche.modes.get_modes",
    "سيفيتش_موديس_سولفير_يجس": "ceviche.modes.solver_eigs",
    "سيفيتش_موديس_صفّي_موديس": "ceviche.modes.filter_modes",
    "سيفيتش_موديس_نورماليز_موديس": "ceviche.modes.normalize_modes",
    "سيفيتش_موديس_يز_إلى_H": "ceviche.modes.Ez_to_H",
    "سيفيتش_وبتيميزيرس_ادام_وبتيميز": "ceviche.optimizers.adam_optimize",
    "سيفيتش_وبتيميزيرس_ستيب_ادام": "ceviche.optimizers.step_adam",
    "سيفيتش_وتيلس_انيبلوت": "ceviche.utils.aniplot",
    "سيفيتش_وتيلس_بدّل_ينديسيس": "ceviche.utils.transpose_indices",
    "سيفيتش_وتيلس_بلوت_سبيكترال_بوير": "ceviche.utils.plot_spectral_power",
    "سيفيتش_وتيلس_بلوك_4": "ceviche.utils.block_4",
    "سيفيتش_وتيلس_جاك_نوم": "ceviche.utils.jac_num",
    "سيفيتش_وتيلس_جراد_نوم": "ceviche.utils.grad_num",
    "سيفيتش_وتيلس_جريد_سينتير_إلى_كسيز": "ceviche.utils.grid_center_to_xyz",
    "سيفيتش_وتيلس_جريد_كسيز_إلى_سينتير": "ceviche.utils.grid_xyz_to_center",
    "سيفيتش_وتيلس_جلب_أقصى_بوير_فريق": "ceviche.utils.get_max_power_freq",
    "سيفيتش_وتيلس_جلب_سبيكترال_بوير": "ceviche.utils.get_spectral_power",
    "سيفيتش_وتيلس_جلب_سبيكتروم": "ceviche.utils.get_spectrum",
    "سيفيتش_وتيلس_جلب_شاب": "ceviche.utils.get_shape",
    "سيفيتش_وتيلس_جلب_قيمة": "ceviche.utils.get_value",
    "سيفيتش_وتيلس_جلب_ينتريس_ينديسيس": "ceviche.utils.get_entries_indices",
    "سيفيتش_وتيلس_دير_نوم": "ceviche.utils.der_num",
    "سيفيتش_وتيلس_ريشاب_إلى_ND": "ceviche.utils.reshape_to_ND",
    "سيفيتش_وتيلس_عشري_2_اري": "ceviche.utils.float_2_array",
    "سيفيتش_وتيلس_فت_جراد": "ceviche.utils.fft_grad",
    "سيفيتش_وتيلس_فجب_ماكير_نوم": "ceviche.utils.vjp_maker_num",
    "سيفيتش_وتيلس_فيك_ز_إلى_كسي": "ceviche.utils.vec_zz_to_xy",
    "سيفيتش_وتيلس_ماك_IO_ماتريسيس": "ceviche.utils.make_IO_matrices",
    "سيفيتش_وتيلس_ماك_راند": "ceviche.utils.make_rand",
    "سيفيتش_وتيلس_ماك_راند_سبارس": "ceviche.utils.make_rand_sparse",
    "سيفيتش_وتيلس_ماك_راند_سبارس_دينسيتي": "ceviche.utils.make_rand_sparse_density",
    "سيفيتش_وتيلس_ماك_راند_كومبليكس": "ceviche.utils.make_rand_complex",
    "سيفيتش_وتيلس_ماك_راند_ينتريس_ينديسيس": "ceviche.utils.make_rand_entries_indices",
    "سيفيتش_وتيلس_ماك_راند_ينديسيس": "ceviche.utils.make_rand_indeces",
    "سيفيتش_وتيلس_ماك_سبارس": "ceviche.utils.make_sparse",
    "سيفيتش_وتيلس_ميسور_فيلدس": "ceviche.utils.measure_fields",
    "سيفيتش_وتيلس_يمار": "ceviche.utils.imarr",
}

CEVICHE_CONSTS = {
    "سيفيتش_ديريفاتيفيس_C_0": "ceviche.derivatives.C_0",
    "سيفيتش_ديريفاتيفيس_ETA_0": "ceviche.derivatives.ETA_0",
    "سيفيتش_ديريفاتيفيس_MU_0": "ceviche.derivatives.MU_0",
    "سيفيتش_ديريفاتيفيس_يبسيلون_0": "ceviche.derivatives.EPSILON_0",
    "سيفيتش_سولفيرس_ATOL": "ceviche.solvers.ATOL",
    "سيفيتش_سولفيرس_HAS_MKL": "ceviche.solvers.HAS_MKL",
    "سيفيتش_سولفيرس_افتراضي_يتيراتيف_ميثود": "ceviche.solvers.DEFAULT_ITERATIVE_METHOD",
    "سيفيتش_فدفد_C_0": "ceviche.fdfd.C_0",
    "سيفيتش_فدفد_ETA_0": "ceviche.fdfd.ETA_0",
    "سيفيتش_فدفد_MU_0": "ceviche.fdfd.MU_0",
    "سيفيتش_فدفد_يبسيلون_0": "ceviche.fdfd.EPSILON_0",
    "سيفيتش_كونستانتس_C_0": "ceviche.constants.C_0",
    "سيفيتش_كونستانتس_ETA_0": "ceviche.constants.ETA_0",
    "سيفيتش_كونستانتس_MU_0": "ceviche.constants.MU_0",
    "سيفيتش_كونستانتس_يبسيلون_0": "ceviche.constants.EPSILON_0",
    "سيفيتش_موديس_C_0": "ceviche.modes.C_0",
    "سيفيتش_موديس_ETA_0": "ceviche.modes.ETA_0",
    "سيفيتش_موديس_MU_0": "ceviche.modes.MU_0",
    "سيفيتش_موديس_يبسيلون_0": "ceviche.modes.EPSILON_0",
}

IMPORT_MODULES = ['ceviche', 'ceviche.constants', 'ceviche.derivatives', 'ceviche.fdfd', 'ceviche.fdtd', 'ceviche.jacobians', 'ceviche.modes', 'ceviche.optimizers', 'ceviche.primitives', 'ceviche.solvers', 'ceviche.sources', 'ceviche.utils', 'ceviche.viz']
IMPORT_CHECK = r"(?<![\w.])(?:ceviche)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CEVICHE_HELP = [
    "# ceviche - مكتبة ceviche للغة APL",
]

_CEVICHE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ceviche_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CEVICHE_CONSTS:
        return CEVICHE_CONSTS[word]
    if word in CEVICHE_FUNCS:
        return CEVICHE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CEVICHE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CEVICHE_TOKEN.sub(_ceviche_replace, text)
