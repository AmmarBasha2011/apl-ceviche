# مكتبة ceviche للغة APL

مكتبة ceviche للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ceviche`.

## التثبيت

```
عمار مكتبة تحميل ceviche
```

أو من داخل مشروعك:

```apl
استورد ceviche
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ceviche`، فلازم تكون متسطبة:

```
pip install ceviche
```

## الكلمات اللي بتضيفها

**100 عنصراً عربياً** (الدوال: 81، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيفيتش_بريميتيفيس_جراد_سب_سولف_ب_اعكس` | `ceviche.primitives.grad_sp_solve_b_reverse` | دالة |
| `سيفيتش_بريميتيفيس_جراد_سب_سولف_ب_فوروارد` | `ceviche.primitives.grad_sp_solve_b_forward` | دالة |
| `سيفيتش_بريميتيفيس_جراد_سب_سولف_نل_ب` | `ceviche.primitives.grad_sp_solve_nl_b` | دالة |
| `سيفيتش_بريميتيفيس_جراد_سب_سولف_نل_باراميتيرس` | `ceviche.primitives.grad_sp_solve_nl_parameters` | دالة |
| `سيفيتش_بريميتيفيس_جراد_سب_سولف_ينتريس_اعكس` | `ceviche.primitives.grad_sp_solve_entries_reverse` | دالة |
| `سيفيتش_بريميتيفيس_جراد_سب_سولف_ينتريس_فوروارد` | `ceviche.primitives.grad_sp_solve_entries_forward` | دالة |
| `سيفيتش_بريميتيفيس_جراد_سب_مولت_كس_اعكس` | `ceviche.primitives.grad_sp_mult_x_reverse` | دالة |
| `سيفيتش_بريميتيفيس_جراد_سب_مولت_كس_فوروارد` | `ceviche.primitives.grad_sp_mult_x_forward` | دالة |
| `سيفيتش_بريميتيفيس_جراد_سب_مولت_ينتريس_اعكس` | `ceviche.primitives.grad_sp_mult_entries_reverse` | دالة |
| `سيفيتش_بريميتيفيس_جراد_سب_مولت_ينتريس_فوروارد` | `ceviche.primitives.grad_sp_mult_entries_forward` | دالة |
| `سيفيتش_بريميتيفيس_جراد_سبسب_مولت_ينتريس_ا_اعكس` | `ceviche.primitives.grad_spsp_mult_entries_a_reverse` | دالة |
| `سيفيتش_بريميتيفيس_جراد_سبسب_مولت_ينتريس_ا_فوروارد` | `ceviche.primitives.grad_spsp_mult_entries_a_forward` | دالة |
| `سيفيتش_بريميتيفيس_جراد_سبسب_مولت_ينتريس_كس_اعكس` | `ceviche.primitives.grad_spsp_mult_entries_x_reverse` | دالة |
| `سيفيتش_بريميتيفيس_جراد_سبسب_مولت_ينتريس_كس_فوروارد` | `ceviche.primitives.grad_spsp_mult_entries_x_forward` | دالة |
| `سيفيتش_بريميتيفيس_سب_سولف_نل` | `ceviche.primitives.sp_solve_nl` | دالة |
| `سيفيتش_جاكوبيانس_جاكوبيان` | `ceviche.jacobians.jacobian` | دالة |
| `سيفيتش_ديريفاتيفيس_إنشاء_S_ماتريسيس` | `ceviche.derivatives.create_S_matrices` | دالة |
| `سيفيتش_ديريفاتيفيس_إنشاء_دوس` | `ceviche.derivatives.createDws` | دالة |
| `سيفيتش_ديريفاتيفيس_إنشاء_سفاكتور` | `ceviche.derivatives.create_sfactor` | دالة |
| `سيفيتش_ديريفاتيفيس_إنشاء_سفاكتور_ب` | `ceviche.derivatives.create_sfactor_b` | دالة |
| `سيفيتش_ديريفاتيفيس_إنشاء_سفاكتور_ف` | `ceviche.derivatives.create_sfactor_f` | دالة |
| `سيفيتش_ديريفاتيفيس_س_قيمة` | `ceviche.derivatives.s_value` | دالة |
| `سيفيتش_ديريفاتيفيس_سيج_و` | `ceviche.derivatives.sig_w` | دالة |
| `سيفيتش_ديريفاتيفيس_كورل_E` | `ceviche.derivatives.curl_E` | دالة |
| `سيفيتش_ديريفاتيفيس_كورل_H` | `ceviche.derivatives.curl_H` | دالة |
| `سيفيتش_ديريفاتيفيس_كومبوت_ديريفاتيف_ماتريسيس` | `ceviche.derivatives.compute_derivative_matrices` | دالة |
| `سيفيتش_ديريفاتيفيس_ماك_دكسب` | `ceviche.derivatives.make_Dxb` | دالة |
| `سيفيتش_ديريفاتيفيس_ماك_دكسف` | `ceviche.derivatives.make_Dxf` | دالة |
| `سيفيتش_ديريفاتيفيس_ماك_ديب` | `ceviche.derivatives.make_Dyb` | دالة |
| `سيفيتش_ديريفاتيفيس_ماك_ديف` | `ceviche.derivatives.make_Dyf` | دالة |
| `سيفيتش_ساورسيس_ب_TFSF` | `ceviche.sources.b_TFSF` | دالة |
| `سيفيتش_ساورسيس_كومبوت_Q` | `ceviche.sources.compute_Q` | دالة |
| `سيفيتش_ساورسيس_كومبوت_ف` | `ceviche.sources.compute_f` | دالة |
| `سيفيتش_سولفيرس_سولف_لينير` | `ceviche.solvers.solve_linear` | دالة |
| `سيفيتش_فدفد_فدفد` | `ceviche.fdfd.fdfd` | دالة |
| `سيفيتش_فدفد_فدفد_3_د` | `ceviche.fdfd.fdfd_3d` | دالة |
| `سيفيتش_فدفد_فدفد_سولف` | `ceviche.fdfd.fdfd.solve` | دالة |
| `سيفيتش_فدفد_فدفد_مف_يز` | `ceviche.fdfd.fdfd_mf_ez` | دالة |
| `سيفيتش_فدفد_فدفد_مف_يز_سولف` | `ceviche.fdfd.fdfd_mf_ez.solve` | دالة |
| `سيفيتش_فدفد_فدفد_هز` | `ceviche.fdfd.fdfd_hz` | دالة |
| `سيفيتش_فدفد_فدفد_يز` | `ceviche.fdfd.fdfd_ez` | دالة |
| `سيفيتش_فيز_ابس` | `ceviche.viz.abs` | دالة |
| `سيفيتش_فيز_ريل` | `ceviche.viz.real` | دالة |
| `سيفيتش_موديس_أدرج_نمط` | `ceviche.modes.insert_mode` | دالة |
| `سيفيتش_موديس_جلب_موديس` | `ceviche.modes.get_modes` | دالة |
| `سيفيتش_موديس_سولفير_يجس` | `ceviche.modes.solver_eigs` | دالة |
| `سيفيتش_موديس_صفّي_موديس` | `ceviche.modes.filter_modes` | دالة |
| `سيفيتش_موديس_نورماليز_موديس` | `ceviche.modes.normalize_modes` | دالة |
| `سيفيتش_موديس_يز_إلى_H` | `ceviche.modes.Ez_to_H` | دالة |
| `سيفيتش_وبتيميزيرس_ادام_وبتيميز` | `ceviche.optimizers.adam_optimize` | دالة |
| `سيفيتش_وبتيميزيرس_ستيب_ادام` | `ceviche.optimizers.step_adam` | دالة |
| `سيفيتش_وتيلس_انيبلوت` | `ceviche.utils.aniplot` | دالة |
| `سيفيتش_وتيلس_بدّل_ينديسيس` | `ceviche.utils.transpose_indices` | دالة |
| `سيفيتش_وتيلس_بلوت_سبيكترال_بوير` | `ceviche.utils.plot_spectral_power` | دالة |
| `سيفيتش_وتيلس_بلوك_4` | `ceviche.utils.block_4` | دالة |
| `سيفيتش_وتيلس_جاك_نوم` | `ceviche.utils.jac_num` | دالة |
| `سيفيتش_وتيلس_جراد_نوم` | `ceviche.utils.grad_num` | دالة |
| `سيفيتش_وتيلس_جريد_سينتير_إلى_كسيز` | `ceviche.utils.grid_center_to_xyz` | دالة |
| `سيفيتش_وتيلس_جريد_كسيز_إلى_سينتير` | `ceviche.utils.grid_xyz_to_center` | دالة |
| `سيفيتش_وتيلس_جلب_أقصى_بوير_فريق` | `ceviche.utils.get_max_power_freq` | دالة |
| `سيفيتش_وتيلس_جلب_سبيكترال_بوير` | `ceviche.utils.get_spectral_power` | دالة |
| `سيفيتش_وتيلس_جلب_سبيكتروم` | `ceviche.utils.get_spectrum` | دالة |
| `سيفيتش_وتيلس_جلب_شاب` | `ceviche.utils.get_shape` | دالة |
| `سيفيتش_وتيلس_جلب_قيمة` | `ceviche.utils.get_value` | دالة |
| `سيفيتش_وتيلس_جلب_ينتريس_ينديسيس` | `ceviche.utils.get_entries_indices` | دالة |
| `سيفيتش_وتيلس_دير_نوم` | `ceviche.utils.der_num` | دالة |
| `سيفيتش_وتيلس_ريشاب_إلى_ND` | `ceviche.utils.reshape_to_ND` | دالة |
| `سيفيتش_وتيلس_عشري_2_اري` | `ceviche.utils.float_2_array` | دالة |
| `سيفيتش_وتيلس_فت_جراد` | `ceviche.utils.fft_grad` | دالة |
| `سيفيتش_وتيلس_فجب_ماكير_نوم` | `ceviche.utils.vjp_maker_num` | دالة |
| `سيفيتش_وتيلس_فيك_ز_إلى_كسي` | `ceviche.utils.vec_zz_to_xy` | دالة |
| `سيفيتش_وتيلس_ماك_IO_ماتريسيس` | `ceviche.utils.make_IO_matrices` | دالة |
| `سيفيتش_وتيلس_ماك_راند` | `ceviche.utils.make_rand` | دالة |
| `سيفيتش_وتيلس_ماك_راند_سبارس` | `ceviche.utils.make_rand_sparse` | دالة |
| `سيفيتش_وتيلس_ماك_راند_سبارس_دينسيتي` | `ceviche.utils.make_rand_sparse_density` | دالة |
| `سيفيتش_وتيلس_ماك_راند_كومبليكس` | `ceviche.utils.make_rand_complex` | دالة |
| `سيفيتش_وتيلس_ماك_راند_ينتريس_ينديسيس` | `ceviche.utils.make_rand_entries_indices` | دالة |
| `سيفيتش_وتيلس_ماك_راند_ينديسيس` | `ceviche.utils.make_rand_indeces` | دالة |
| `سيفيتش_وتيلس_ماك_سبارس` | `ceviche.utils.make_sparse` | دالة |
| `سيفيتش_وتيلس_ميسور_فيلدس` | `ceviche.utils.measure_fields` | دالة |
| `سيفيتش_وتيلس_يمار` | `ceviche.utils.imarr` | دالة |
| `سيفيتش_ديريفاتيفيس_C_0` | `ceviche.derivatives.C_0` | ثابت |
| `سيفيتش_ديريفاتيفيس_ETA_0` | `ceviche.derivatives.ETA_0` | ثابت |
| `سيفيتش_ديريفاتيفيس_MU_0` | `ceviche.derivatives.MU_0` | ثابت |
| `سيفيتش_ديريفاتيفيس_يبسيلون_0` | `ceviche.derivatives.EPSILON_0` | ثابت |
| `سيفيتش_سولفيرس_ATOL` | `ceviche.solvers.ATOL` | ثابت |
| `سيفيتش_سولفيرس_HAS_MKL` | `ceviche.solvers.HAS_MKL` | ثابت |
| `سيفيتش_سولفيرس_افتراضي_يتيراتيف_ميثود` | `ceviche.solvers.DEFAULT_ITERATIVE_METHOD` | ثابت |
| `سيفيتش_فدفد_C_0` | `ceviche.fdfd.C_0` | ثابت |
| `سيفيتش_فدفد_ETA_0` | `ceviche.fdfd.ETA_0` | ثابت |
| `سيفيتش_فدفد_MU_0` | `ceviche.fdfd.MU_0` | ثابت |
| `سيفيتش_فدفد_يبسيلون_0` | `ceviche.fdfd.EPSILON_0` | ثابت |
| `سيفيتش_كونستانتس_C_0` | `ceviche.constants.C_0` | ثابت |
| `سيفيتش_كونستانتس_ETA_0` | `ceviche.constants.ETA_0` | ثابت |
| `سيفيتش_كونستانتس_MU_0` | `ceviche.constants.MU_0` | ثابت |
| `سيفيتش_كونستانتس_يبسيلون_0` | `ceviche.constants.EPSILON_0` | ثابت |
| `سيفيتش_موديس_C_0` | `ceviche.modes.C_0` | ثابت |
| `سيفيتش_موديس_ETA_0` | `ceviche.modes.ETA_0` | ثابت |
| `سيفيتش_موديس_MU_0` | `ceviche.modes.MU_0` | ثابت |
| `سيفيتش_موديس_يبسيلون_0` | `ceviche.modes.EPSILON_0` | ثابت |
