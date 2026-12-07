"""مولّد تلقائياً — مكتبة structuredca لـ APL.

مكتبة structuredca للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية structuredca، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STRUCTUREDCA_FUNCS = {
    "ستروكتوريدكا_اليجنير_ستروكتور_تسلسل_اليجنمينت_ستروكتور_تسلسل_اليجنمينت": "structuredca.aligner.structure_sequence_alignment.StructureSequenceAlignment",
    "ستروكتوريدكا_اليجنير_ستروكتور_تسلسل_اليجنمينت_ستروكتور_تسلسل_اليجنمينت_جلب_اليجنمينت_وارنينج": "structuredca.aligner.structure_sequence_alignment.StructureSequenceAlignment.get_alignment_warning",
    "ستروكتوريدكا_اليجنير_ستروكتور_تسلسل_اليجنمينت_ستروكتور_تسلسل_اليجنمينت_جلب_اليجنمينت_وارنينجس_قائمة": "structuredca.aligner.structure_sequence_alignment.StructureSequenceAlignment.get_alignment_warnings_list",
    "ستروكتوريدكا_اليجنير_ستروكتور_تسلسل_اليجنمينت_ستروكتور_تسلسل_اليجنمينت_كونفيرت_إلى_تسلسل_موتاتيون": "structuredca.aligner.structure_sequence_alignment.StructureSequenceAlignment.convert_to_sequence_mutation",
    "ستروكتوريدكا_اليجنير_ستروكتور_تسلسل_اليجنمينت_ستروكتور_تسلسل_اليجنمينت_كونفيرت_إلى_ستروكتور_موتاتيون": "structuredca.aligner.structure_sequence_alignment.StructureSequenceAlignment.convert_to_structure_mutation",
    "ستروكتوريدكا_اليجنير_ستروكتور_تسلسل_اليجنمينت_ستروكتور_تسلسل_اليجنمينت_هل_تسلسل_ريسيدوي_اليجنيد": "structuredca.aligner.structure_sequence_alignment.StructureSequenceAlignment.is_sequence_residue_aligned",
    "ستروكتوريدكا_اليجنير_ستروكتور_تسلسل_اليجنمينت_ستروكتور_تسلسل_اليجنمينت_هل_ستروكتور_ريسيدوي_اليجنيد": "structuredca.aligner.structure_sequence_alignment.StructureSequenceAlignment.is_structure_residue_aligned",
    "ستروكتوريدكا_اليجنير_لينير_يكسترابولاتيون_لينير_يكسترابولاتيون": "structuredca.aligner.linear_extrapolation.LinearExtrapolation",
    "ستروكتوريدكا_اليجنير_لينير_يكسترابولاتيون_لينير_يكسترابولاتيون_يكسترابولات_دياجونال_ماتريكس": "structuredca.aligner.linear_extrapolation.LinearExtrapolation.extrapolate_diagonal_matrix",
    "ستروكتوريدكا_اليجنير_لينير_يكسترابولاتيون_لينير_يكسترابولاتيون_يكسترابولات_مارجينال_ماتريكس": "structuredca.aligner.linear_extrapolation.LinearExtrapolation.extrapolate_marginal_matrix",
    "ستروكتوريدكا_تسلسل_امينو_اسيد_امينو_اسيد": "structuredca.sequence.amino_acid.AminoAcid",
    "ستروكتوريدكا_تسلسل_امينو_اسيد_امينو_اسيد_بارس_ثري": "structuredca.sequence.amino_acid.AminoAcid.parse_three",
    "ستروكتوريدكا_تسلسل_امينو_اسيد_امينو_اسيد_ثري_يكسيستس": "structuredca.sequence.amino_acid.AminoAcid.three_exists",
    "ستروكتوريدكا_تسلسل_امينو_اسيد_امينو_اسيد_جلب_جاب": "structuredca.sequence.amino_acid.AminoAcid.get_gap",
    "ستروكتوريدكا_تسلسل_امينو_اسيد_امينو_اسيد_جلب_كل": "structuredca.sequence.amino_acid.AminoAcid.get_all",
    "ستروكتوريدكا_تسلسل_امينو_اسيد_امينو_اسيد_جلب_ونكنون": "structuredca.sequence.amino_acid.AminoAcid.get_unknown",
    "ستروكتوريدكا_تسلسل_امينو_اسيد_امينو_اسيد_هل_امينوسيد": "structuredca.sequence.amino_acid.AminoAcid.is_aminoacid",
    "ستروكتوريدكا_تسلسل_امينو_اسيد_امينو_اسيد_هل_جاب": "structuredca.sequence.amino_acid.AminoAcid.is_gap",
    "ستروكتوريدكا_تسلسل_امينو_اسيد_امينو_اسيد_هل_ستاندارد": "structuredca.sequence.amino_acid.AminoAcid.is_standard",
    "ستروكتوريدكا_تسلسل_امينو_اسيد_امينو_اسيد_هل_ونكنون": "structuredca.sequence.amino_acid.AminoAcid.is_unknown",
    "ستروكتوريدكا_تسلسل_امينو_اسيد_امينو_اسيد_واحد_يكسيستس": "structuredca.sequence.amino_acid.AminoAcid.one_exists",
    "ستروكتوريدكا_تسلسل_امينو_اسيد_امينو_اسيد_يد_يكسيستس": "structuredca.sequence.amino_acid.AminoAcid.id_exists",
    "ستروكتوريدكا_تسلسل_بيرويس_اليجنمينت_بيرويس_اليجنمينت": "structuredca.sequence.pairwise_alignment.PairwiseAlignment",
    "ستروكتوريدكا_تسلسل_بيرويس_اليجنمينت_بيرويس_اليجنمينت_اكتب": "structuredca.sequence.pairwise_alignment.PairwiseAlignment.write",
    "ستروكتوريدكا_تسلسل_بيرويس_اليجنمينت_بيرويس_اليجنمينت_جلب_جابس_رانجيس": "structuredca.sequence.pairwise_alignment.PairwiseAlignment.get_gaps_ranges",
    "ستروكتوريدكا_تسلسل_بيرويس_اليجنمينت_بيرويس_اليجنمينت_جلب_مابينج": "structuredca.sequence.pairwise_alignment.PairwiseAlignment.get_mapping",
    "ستروكتوريدكا_تسلسل_بيرويس_اليجنمينت_بيرويس_اليجنمينت_شو": "structuredca.sequence.pairwise_alignment.PairwiseAlignment.show",
    "ستروكتوريدكا_تسلسل_بيرويس_اليجنمينت_بيرويس_اليجنمينت_فيرسيون_هل_جريتير_ثان": "structuredca.sequence.pairwise_alignment.PairwiseAlignment.version_is_greater_than",
    "ستروكتوريدكا_تسلسل_تسلسل_تسلسل": "structuredca.sequence.sequence.Sequence",
    "ستروكتوريدكا_تسلسل_تسلسل_تسلسل_إلى_فاستا_نص": "structuredca.sequence.sequence.Sequence.to_fasta_string",
    "ستروكتوريدكا_تسلسل_تسلسل_تسلسل_اكتب": "structuredca.sequence.sequence.Sequence.write",
    "ستروكتوريدكا_تسلسل_تسلسل_تسلسل_تسلسل_شورت": "structuredca.sequence.sequence.Sequence.seq_short",
    "ستروكتوريدكا_تسلسل_تسلسل_تسلسل_جاب_راتيو": "structuredca.sequence.sequence.Sequence.gap_ratio",
    "ستروكتوريدكا_تسلسل_تسلسل_تسلسل_قائمة_كل_سينجل_موتاتيونس": "structuredca.sequence.sequence.Sequence.list_all_single_mutations",
    "ستروكتوريدكا_تسلسل_تسلسل_تسلسل_ن_جابس": "structuredca.sequence.sequence.Sequence.n_gaps",
    "ستروكتوريدكا_تسلسل_تسلسل_تسلسل_ن_نون_جابس": "structuredca.sequence.sequence.Sequence.n_non_gaps",
    "ستروكتوريدكا_تسلسل_تسلسل_تسلسل_هل_كل_امينو_اسيدس": "structuredca.sequence.sequence.Sequence.is_all_amino_acids",
    "ستروكتوريدكا_تسلسل_تسلسل_تسلسل_هل_موتاتيون_كومباتيبل": "structuredca.sequence.sequence.Sequence.is_mutation_compatible",
    "ستروكتوريدكا_تسلسل_تسلسل_تسلسل_يحتوي_جابس": "structuredca.sequence.sequence.Sequence.contains_gaps",
    "ستروكتوريدكا_تسلسل_فاستا_ريدير_فاستا_تدفق": "structuredca.sequence.fasta_reader.FastaStream",
    "ستروكتوريدكا_تسلسل_فاستا_ريدير_فاستا_تدفق_أغلق": "structuredca.sequence.fasta_reader.FastaStream.close",
    "ستروكتوريدكا_تسلسل_فاستا_ريدير_فاستا_تدفق_جلب_التالي": "structuredca.sequence.fasta_reader.FastaStream.get_next",
    "ستروكتوريدكا_تسلسل_فاستا_ريدير_فاستا_تدفق_جلب_كل": "structuredca.sequence.fasta_reader.FastaStream.get_all",
    "ستروكتوريدكا_تسلسل_فاستا_ريدير_فاستا_ريدير": "structuredca.sequence.fasta_reader.FastaReader",
    "ستروكتوريدكا_تسلسل_فاستا_ريدير_فاستا_ريدير_اقرأ_أول_تسلسل": "structuredca.sequence.fasta_reader.FastaReader.read_first_sequence",
    "ستروكتوريدكا_تسلسل_فاستا_ريدير_فاستا_ريدير_اقرأ_سيكوينسيس": "structuredca.sequence.fasta_reader.FastaReader.read_sequences",
    "ستروكتوريدكا_تسلسل_فاستا_ريدير_فاستا_ريدير_عدد_سيكوينسيس": "structuredca.sequence.fasta_reader.FastaReader.count_sequences",
    "ستروكتوريدكا_تسلسل_فاستا_ريدير_فاستا_ريدير_فيلينام": "structuredca.sequence.fasta_reader.FastaReader.filename",
    "ستروكتوريدكا_تسلسل_مسا_MSA": "structuredca.sequence.msa.MSA",
    "ستروكتوريدكا_تسلسل_مسا_MSA_اكتب": "structuredca.sequence.msa.MSA.write",
    "ستروكتوريدكا_تسلسل_مسا_MSA_جاب_راتيوس_بوسيتيونس": "structuredca.sequence.msa.MSA.gap_ratios_positions",
    "ستروكتوريدكا_تسلسل_موتاتيون_اقرأ_موتاتيونس_ملف": "structuredca.sequence.mutation.read_mutations_file",
    "ستروكتوريدكا_تسلسل_موتاتيون_موتاتيون": "structuredca.sequence.mutation.Mutation",
    "ستروكتوريدكا_تسلسل_موتاتيون_موتاتيون_بارس_سينجل_موتاتيون": "structuredca.sequence.mutation.Mutation.parse_single_mutation",
    "ستروكتوريدكا_تسلسل_موتاتيون_موتاتيون_بارس_موتاتيونس_قائمة": "structuredca.sequence.mutation.Mutation.parse_mutations_list",
    "ستروكتوريدكا_تسلسل_موتاتيون_موتاتيون_هل_تريفيال": "structuredca.sequence.mutation.Mutation.is_trivial",
    "ستروكتوريدكا_دكا_موديل_بيانات_ستروكتوريس_سبارس_J_سبارس_J": "structuredca.dca_model.data_structures.sparse_J.SparseJ",
    "ستروكتوريدكا_دكا_موديل_بيانات_ستروكتوريس_سبارس_J_سبارس_J_إلى_نومبي": "structuredca.dca_model.data_structures.sparse_J.SparseJ.to_numpy",
    "ستروكتوريدكا_دكا_موديل_بيانات_ستروكتوريس_سبارس_J_سبارس_J_جلب": "structuredca.dca_model.data_structures.sparse_J.SparseJ.get",
    "ستروكتوريدكا_دكا_موديل_بيانات_ستروكتوريس_سبارس_J_سبارس_J_جلب_جيج": "structuredca.dca_model.data_structures.sparse_J.SparseJ.get_Jij",
    "ستروكتوريدكا_دكا_موديل_بيانات_ستروكتوريس_سبارس_J_سبارس_J_جلب_جيج_يكسيبت_آخر_فهرس": "structuredca.dca_model.data_structures.sparse_J.SparseJ.get_Jij_except_last_index",
    "ستروكتوريدكا_دكا_موديل_بيانات_ستروكتوريس_سبارس_J_سبارس_J_جلب_فرق_شريحة": "structuredca.dca_model.data_structures.sparse_J.SparseJ.get_delta_slice",
    "ستروكتوريدكا_دكا_موديل_بيانات_ستروكتوريس_سبارس_J_سبارس_J_حجم_سبارس_بايتات": "structuredca.dca_model.data_structures.sparse_J.SparseJ.size_sparse_bytes",
    "ستروكتوريدكا_دكا_موديل_بيانات_ستروكتوريس_سبارس_J_سبارس_J_حجم_فول_بايتات": "structuredca.dca_model.data_structures.sparse_J.SparseJ.size_full_bytes",
    "ستروكتوريدكا_دكا_موديل_بيانات_ستروكتوريس_سبارس_J_سبارس_J_ضبط_سيميتريكالي": "structuredca.dca_model.data_structures.sparse_J.SparseJ.set_symmetrically",
    "ستروكتوريدكا_دكا_موديل_بيانات_ستروكتوريس_سبارس_J_سبارس_J_ضبط_سيميتريكالي_سبارس": "structuredca.dca_model.data_structures.sparse_J.SparseJ.set_symmetrically_sparse",
    "ستروكتوريدكا_دكا_موديل_بيانات_ستروكتوريس_سبارس_J_سبارس_J_ضبط_سيميتريكالي_فول": "structuredca.dca_model.data_structures.sparse_J.SparseJ.set_symmetrically_full",
    "ستروكتوريدكا_دكا_موديل_بيانات_ستروكتوريس_سبارس_J_سبارس_J_ضبط_سيميتريكالي_يكسيبت_آخر_فهرس": "structuredca.dca_model.data_structures.sparse_J.SparseJ.set_symmetrically_except_last_index",
    "ستروكتوريدكا_دكا_موديل_بيانات_ستروكتوريس_سبارس_J_سبارس_J_ضبط_سيميتريكالي_يكسيبت_آخر_فهرس_سبارس": "structuredca.dca_model.data_structures.sparse_J.SparseJ.set_symmetrically_except_last_index_sparse",
    "ستروكتوريدكا_دكا_موديل_بيانات_ستروكتوريس_سبارس_J_سبارس_J_ضبط_سيميتريكالي_يكسيبت_آخر_فهرس_فول": "structuredca.dca_model.data_structures.sparse_J.SparseJ.set_symmetrically_except_last_index_full",
    "ستروكتوريدكا_دكا_موديل_بيانات_ستروكتوريس_سبارس_J_سبارس_J_هل_ضبط": "structuredca.dca_model.data_structures.sparse_J.SparseJ.is_set",
    "ستروكتوريدكا_دكا_موديل_بيانات_ستروكتوريس_سبارس_ماتريكس_سبارس_ماتريكس": "structuredca.dca_model.data_structures.sparse_matrix.SparseMatrix",
    "ستروكتوريدكا_دكا_موديل_بيانات_ستروكتوريس_سبارس_ماتريكس_سبارس_ماتريكس_جلب": "structuredca.dca_model.data_structures.sparse_matrix.SparseMatrix.get",
    "ستروكتوريدكا_دكا_موديل_بيانات_ستروكتوريس_سبارس_ماتريكس_سبارس_ماتريكس_ضبط": "structuredca.dca_model.data_structures.sparse_matrix.SparseMatrix.set",
    "ستروكتوريدكا_دكا_موديل_بيانات_ستروكتوريس_سبارس_ماتريكس_سبارس_ماتريكس_هل_ضبط": "structuredca.dca_model.data_structures.sparse_matrix.SparseMatrix.is_set",
    "ستروكتوريدكا_دكا_موديل_جاوج_جاوج": "structuredca.dca_model.gauge.Gauge",
    "ستروكتوريدكا_دكا_موديل_جاوج_جاوج_فيكس_زيرو_مجموع": "structuredca.dca_model.gauge.Gauge.fix_zero_sum",
    "ستروكتوريدكا_دكا_موديل_جاوج_جاوج_فيكس_لاتيك_جاس": "structuredca.dca_model.gauge.Gauge.fix_lattice_gas",
    "ستروكتوريدكا_دكا_موديل_دكا_سولفيرس_بلمدكا_بلمدكا_بلم_DCA": "structuredca.dca_model.dca_solvers.plmdca.plmdca.PlmDCA",
    "ستروكتوريدكا_دكا_موديل_دكا_سولفيرس_بلمدكا_بلمدكا_بلم_DCA_كلاس_اسم": "structuredca.dca_model.dca_solvers.plmdca.plmdca.PlmDCA.class_name",
    "ستروكتوريدكا_دكا_موديل_دكا_سولفيرس_بلمدكا_بلمدكا_بلم_DCA_كومبوت_كويفيسينتس": "structuredca.dca_model.dca_solvers.plmdca.plmdca.PlmDCA.compute_coefficients",
    "ستروكتوريدكا_دكا_موديل_دكا_سولفيرس_دكا_سولفير_DCA_سولفير": "structuredca.dca_model.dca_solvers.dca_solver.DCASolver",
    "ستروكتوريدكا_دكا_موديل_دكا_سولفيرس_دكا_سولفير_DCA_سولفير_كلاس_اسم": "structuredca.dca_model.dca_solvers.dca_solver.DCASolver.class_name",
    "ستروكتوريدكا_دكا_موديل_دكا_سولفيرس_دكا_سولفير_DCA_سولفير_كومبوت_كويفيسينتس": "structuredca.dca_model.dca_solvers.dca_solver.DCASolver.compute_coefficients",
    "ستروكتوريدكا_دكا_موديل_دكا_سولفيرس_دكا_سولفير_DCA_سولفير_هل_ستاندارد_دكا": "structuredca.dca_model.dca_solvers.dca_solver.DCASolver.is_standard_dca",
    "ستروكتوريدكا_دكا_موديل_دكا_موديل_DCA_موديل": "structuredca.dca_model.dca_model.DCAModel",
    "ستروكتوريدكا_دكا_موديل_دكا_موديل_DCA_موديل_افج_كونتاكتس": "structuredca.dca_model.dca_model.DCAModel.avg_contacts",
    "ستروكتوريدكا_دكا_موديل_دكا_موديل_DCA_موديل_اقرأ_كويف": "structuredca.dca_model.dca_model.DCAModel.read_coeff",
    "ستروكتوريدكا_دكا_موديل_دكا_موديل_DCA_موديل_اكتب_كويف": "structuredca.dca_model.dca_model.DCAModel.write_coeff",
    "ستروكتوريدكا_دكا_موديل_دكا_موديل_DCA_موديل_بوسيتيون_بروبابيليتيس": "structuredca.dca_model.dca_model.DCAModel.position_probabilities",
    "ستروكتوريدكا_دكا_موديل_دكا_موديل_DCA_موديل_شو": "structuredca.dca_model.dca_model.DCAModel.show",
    "ستروكتوريدكا_دكا_موديل_دكا_موديل_DCA_موديل_فروبينيوس_نورم": "structuredca.dca_model.dca_model.DCAModel.frobenius_norm",
    "ستروكتوريدكا_دكا_موديل_دكا_موديل_DCA_موديل_فيكس_زيرو_مجموع_جاوج": "structuredca.dca_model.dca_model.DCAModel.fix_zero_sum_gauge",
    "ستروكتوريدكا_دكا_موديل_دكا_موديل_DCA_موديل_فيكس_لاتيك_جاس_جاوج": "structuredca.dca_model.dca_model.DCAModel.fix_lattice_gas_gauge",
    "ستروكتوريدكا_دكا_موديل_دكا_موديل_DCA_موديل_كونتاكتس_راتيو": "structuredca.dca_model.dca_model.DCAModel.contacts_ratio",
    "ستروكتوريدكا_دكا_موديل_دكا_موديل_DCA_موديل_ن_كونتاكتس": "structuredca.dca_model.dca_model.DCAModel.n_contacts",
    "ستروكتوريدكا_دكا_موديل_دكا_موديل_DCA_موديل_ن_كونتاكتس_أقصى": "structuredca.dca_model.dca_model.DCAModel.n_contacts_max",
    "ستروكتوريدكا_دكا_موديل_دكا_موديل_DCA_موديل_يفال_تسلسل": "structuredca.dca_model.dca_model.DCAModel.eval_sequence",
    "ستروكتوريدكا_دكا_موديل_دكا_موديل_DCA_موديل_يفال_تسلسل_ه_J": "structuredca.dca_model.dca_model.DCAModel.eval_sequence_hJ",
    "ستروكتوريدكا_دكا_موديل_دكا_موديل_DCA_موديل_يفال_موتاتيون": "structuredca.dca_model.dca_model.DCAModel.eval_mutation",
    "ستروكتوريدكا_دكا_موديل_دكا_موديل_DCA_موديل_يفال_موتاتيون_ه_J": "structuredca.dca_model.dca_model.DCAModel.eval_mutation_hJ",
    "ستروكتوريدكا_دكا_موديل_دكا_موديل_DCA_موديل_يفال_موتاتيون_ه_جار": "structuredca.dca_model.dca_model.DCAModel.eval_mutation_hJarr",
    "ستروكتوريدكا_دكا_موديل_دكا_موديل_DCA_موديل_يكسبورت_هيبيرباراميتيرس": "structuredca.dca_model.dca_model.DCAModel.export_hyperparameters",
    "ستروكتوريدكا_دكا_موديل_دكا_موديل_DCA_موديل_ينكود_تسلسل_إلى_يدس": "structuredca.dca_model.dca_model.DCAModel.encode_sequence_to_ids",
    "ستروكتوريدكا_دكا_موديل_دكا_موديل_DCA_موديل_ينيت_دكا": "structuredca.dca_model.dca_model.DCAModel.init_dca",
    "ستروكتوريدكا_ستروكتور_رسا_يو_اقرأ_رسا_طبّق": "structuredca.structure.rsa_io.read_rsa_map",
    "ستروكتوريدكا_ستروكتور_رسا_يو_اكتب_رسا_طبّق": "structuredca.structure.rsa_io.write_rsa_map",
    "ستروكتوريدكا_ستروكتور_ريسيدوي_ريسيدوي": "structuredca.structure.residue.Residue",
    "ستروكتوريدكا_ستروكتور_ريسيدوي_ريسيدوي_فروم_بيوبيثون_ريسيدوي": "structuredca.structure.residue.Residue.from_biopython_residue",
    "ستروكتوريدكا_ستروكتور_ستروكتور_ريدير_ستروكتور_ريدير": "structuredca.structure.structure_reader.StructureReader",
    "ستروكتوريدكا_ستروكتور_ستروكتور_ريدير_ستروكتور_ريدير_اقرأ_بيوبيثون_ستروكتور": "structuredca.structure.structure_reader.StructureReader.read_biopython_structure",
    "ستروكتوريدكا_ستروكتور_ستروكتور_ريدير_ستروكتور_ريدير_جلب_بدب_اسم": "structuredca.structure.structure_reader.StructureReader.get_pdb_name",
    "ستروكتوريدكا_ستروكتور_ستروكتور_ريدير_ستروكتور_ريدير_يملك_فاليد_يكستينتيون": "structuredca.structure.structure_reader.StructureReader.has_valid_extention",
    "ستروكتوريدكا_ستروكتور_ستروكتور_ستروكتور": "structuredca.structure.structure.Structure",
    "ستروكتوريدكا_ستروكتور_ستروكتور_ستروكتور_اقرأ_ديستانك_ماتريكس": "structuredca.structure.structure.Structure.read_distance_matrix",
    "ستروكتوريدكا_ستروكتور_ستروكتور_ستروكتور_اكتب_فاستا": "structuredca.structure.structure.Structure.write_fasta",
    "ستروكتوريدكا_ستروكتور_ستروكتور_ستروكتور_جلب_تارجيت_تسلسل": "structuredca.structure.structure.Structure.get_target_sequence",
    "ستروكتوريدكا_ستروكتور_ستروكتور_ستروكتور_جلب_تسلسل": "structuredca.structure.structure.Structure.get_sequence",
    "ستروكتوريدكا_ستروكتور_ستروكتور_ستروكتور_جلب_ريسيدوي": "structuredca.structure.structure.Structure.get_residue",
    "ستروكتوريدكا_ستروكتور_ستروكتور_ستروكتور_جلب_فاستا": "structuredca.structure.structure.Structure.get_fasta",
    "ستروكتوريدكا_ستروكتور_ستروكتور_ستروكتور_حمّل_ديستانك_ماتريكس": "structuredca.structure.structure.Structure.load_distance_matrix",
    "ستروكتوريدكا_ستروكتور_ستروكتور_ستروكتور_ديستانك_ريسيدويس": "structuredca.structure.structure.Structure.distance_residues",
    "ستروكتوريدكا_ستروكتور_ستروكتور_ستروكتور_ساف_ديستانك_ماتريكس": "structuredca.structure.structure.Structure.save_distance_matrix",
    "ستروكتوريدكا_ستروكتور_ستروكتور_ستروكتور_فولي_كونيكتيد": "structuredca.structure.structure.Structure.fully_connected",
    "ستروكتوريدكا_ستروكتور_ستروكتور_ستروكتور_هل_بروبابلي_يكسبيريمينتال": "structuredca.structure.structure.Structure.is_probably_experimental",
    "ستروكتوريدكا_ستروكتور_ستروكتور_ستروكتور_هل_يكسبيريمينتال": "structuredca.structure.structure.Structure.is_experimental",
    "ستروكتوريدكا_ستروكتوريدكا_ستروكتور_DCA": "structuredca.structuredca.StructureDCA",
    "ستروكتوريدكا_ستروكتوريدكا_ستروكتور_DCA_جلب_بلدت_صفّي": "structuredca.structuredca.StructureDCA.get_plddt_filter",
    "ستروكتوريدكا_ستروكتوريدكا_ستروكتور_DCA_هيلب": "structuredca.structuredca.StructureDCA.help",
    "ستروكتوريدكا_ستروكتوريدكا_ستروكتور_DCA_يفال_بوسيتيونس_تابل": "structuredca.structuredca.StructureDCA.eval_positions_table",
    "ستروكتوريدكا_ستروكتوريدكا_ستروكتور_DCA_يفال_موتاتيونس_تابل": "structuredca.structuredca.StructureDCA.eval_mutations_table",
    "ستروكتوريدكا_ستروكتوريدكا_ستروكتور_DCA_ينيت_دكا": "structuredca.structuredca.StructureDCA.init_dca",
    "ستروكتوريدكا_كلي_كوستوم_هيلب_فورماتير": "structuredca.cli.CustomHelpFormatter",
    "ستروكتوريدكا_كلي_مين": "structuredca.cli.main",
    "ستروكتوريدكا_وتيلس_لوجير_لوجير": "structuredca.utils.logger.Logger",
    "ستروكتوريدكا_وتيلس_لوجير_لوجير_ستيب": "structuredca.utils.logger.Logger.step",
    "ستروكتوريدكا_وتيلس_لوجير_لوجير_سجل": "structuredca.utils.logger.Logger.log",
    "ستروكتوريدكا_وتيلس_لوجير_لوجير_وارنينج": "structuredca.utils.logger.Logger.warning",
    "ستروكتوريدكا_وتيلس_وتيلس_احذف_يكستينسيون": "structuredca.utils.utils.remove_extension",
    "ستروكتوريدكا_وتيلس_وتيلس_فورمات_نص": "structuredca.utils.utils.format_str",
    "ستروكتوريدكا_وتيلس_وتيلس_ميموري_نص": "structuredca.utils.utils.memory_str",
    "ستروكتوريدكا_وتيلس_وتيلس_هل_كونفيرتابل_إلى": "structuredca.utils.utils.is_convertable_to",
    "ستروكتوريدكا_وتيلس_وتيلس_وقت_نص": "structuredca.utils.utils.time_str",
}

STRUCTUREDCA_CONSTS = {
    "ستروكتوريدكا_اليجنير_ستروكتور_تسلسل_اليجنمينت_ستروكتور_تسلسل_اليجنمينت_RSA_TAIL_ينكريمينت": "structuredca.aligner.structure_sequence_alignment.StructureSequenceAlignment.RSA_TAIL_INCREMENT",
    "ستروكتوريدكا_اليجنير_ستروكتور_تسلسل_اليجنمينت_ستروكتور_تسلسل_اليجنمينت_ديستانك_ADJ_باكبون": "structuredca.aligner.structure_sequence_alignment.StructureSequenceAlignment.DISTANCE_ADJ_BACKBONE",
    "ستروكتوريدكا_اليجنير_ستروكتور_تسلسل_اليجنمينت_ستروكتور_تسلسل_اليجنمينت_ديستانك_ADJ_نوباكبون": "structuredca.aligner.structure_sequence_alignment.StructureSequenceAlignment.DISTANCE_ADJ_NOBACKBONE",
    "ستروكتوريدكا_اليجنير_ستروكتور_تسلسل_اليجنمينت_ستروكتور_تسلسل_اليجنمينت_ديستانك_ينكريمينت_باكبون": "structuredca.aligner.structure_sequence_alignment.StructureSequenceAlignment.DISTANCE_INCREMENT_BACKBONE",
    "ستروكتوريدكا_اليجنير_ستروكتور_تسلسل_اليجنمينت_ستروكتور_تسلسل_اليجنمينت_ديستانك_ينكريمينت_نوباكبون": "structuredca.aligner.structure_sequence_alignment.StructureSequenceAlignment.DISTANCE_INCREMENT_NOBACKBONE",
    "ستروكتوريدكا_تسلسل_امينو_اسيد_امينو_اسيد_GAP_ID": "structuredca.sequence.amino_acid.AminoAcid.GAP_ID",
    "ستروكتوريدكا_تسلسل_امينو_اسيد_امينو_اسيد_GAP_NAME": "structuredca.sequence.amino_acid.AminoAcid.GAP_NAME",
    "ستروكتوريدكا_تسلسل_امينو_اسيد_امينو_اسيد_GAP_ONE": "structuredca.sequence.amino_acid.AminoAcid.GAP_ONE",
    "ستروكتوريدكا_تسلسل_امينو_اسيد_امينو_اسيد_GAP_THREE": "structuredca.sequence.amino_acid.AminoAcid.GAP_THREE",
    "ستروكتوريدكا_تسلسل_امينو_اسيد_امينو_اسيد_UNK_ID": "structuredca.sequence.amino_acid.AminoAcid.UNK_ID",
    "ستروكتوريدكا_تسلسل_امينو_اسيد_امينو_اسيد_UNK_NAME": "structuredca.sequence.amino_acid.AminoAcid.UNK_NAME",
    "ستروكتوريدكا_تسلسل_امينو_اسيد_امينو_اسيد_UNK_ONE": "structuredca.sequence.amino_acid.AminoAcid.UNK_ONE",
    "ستروكتوريدكا_تسلسل_امينو_اسيد_امينو_اسيد_UNK_THREE": "structuredca.sequence.amino_acid.AminoAcid.UNK_THREE",
    "ستروكتوريدكا_تسلسل_بيرويس_اليجنمينت_بيرويس_اليجنمينت_GAP_CHAR": "structuredca.sequence.pairwise_alignment.PairwiseAlignment.GAP_CHAR",
    "ستروكتوريدكا_تسلسل_بيرويس_اليجنمينت_بيرويس_اليجنمينت_MATCH_CHAR": "structuredca.sequence.pairwise_alignment.PairwiseAlignment.MATCH_CHAR",
    "ستروكتوريدكا_تسلسل_بيرويس_اليجنمينت_بيرويس_اليجنمينت_ميسماتش_CHAR": "structuredca.sequence.pairwise_alignment.PairwiseAlignment.MISMATCH_CHAR",
    "ستروكتوريدكا_تسلسل_تسلسل_تسلسل_GAP_CHAR": "structuredca.sequence.sequence.Sequence.GAP_CHAR",
    "ستروكتوريدكا_تسلسل_تسلسل_تسلسل_هيدير_START_CHAR": "structuredca.sequence.sequence.Sequence.HEADER_START_CHAR",
    "ستروكتوريدكا_تسلسل_فاستا_ريدير_فاستا_تدفق_هيدير_START_CHAR": "structuredca.sequence.fasta_reader.FastaStream.HEADER_START_CHAR",
    "ستروكتوريدكا_تسلسل_مسا_MSA_GAP_CHAR": "structuredca.sequence.msa.MSA.GAP_CHAR",
    "ستروكتوريدكا_دكا_موديل_جاوج_جاوج_ZERO_SUM": "structuredca.dca_model.gauge.Gauge.ZERO_SUM",
    "ستروكتوريدكا_دكا_موديل_جاوج_جاوج_لاتيك_GAS": "structuredca.dca_model.gauge.Gauge.LATTICE_GAS",
    "ستروكتوريدكا_دكا_موديل_دكا_سولفيرس_بلمدكا_بلمدكا_بلم_DCA_N_AAS": "structuredca.dca_model.dca_solvers.plmdca.plmdca.PlmDCA.N_AAS",
    "ستروكتوريدكا_دكا_موديل_دكا_سولفيرس_بلمدكا_بلمدكا_بلم_DCA_N_ستاتيس": "structuredca.dca_model.dca_solvers.plmdca.plmdca.PlmDCA.N_STATES",
    "ستروكتوريدكا_دكا_موديل_دكا_موديل_DCA_موديل_N_ستاتيس": "structuredca.dca_model.dca_model.DCAModel.N_STATES",
    "ستروكتوريدكا_ستروكتور_ريسيدوي_ريسيدوي_MAX_سورفاك_افتراضي": "structuredca.structure.residue.Residue.MAX_SURFACE_DEFAULT",
    "ستروكتوريدكا_ستروكتور_ستروكتور_ريدير_ستروكتور_ريدير_READ_FILE_ينكودينج": "structuredca.structure.structure_reader.StructureReader.READ_FILE_ENCODING",
    "ستروكتوريدكا_ستروكتور_ستروكتور_ستروكتور_اكسيبتيد_CHAIN_ديسكريبتورس": "structuredca.structure.structure.Structure.ACCEPTED_CHAIN_DESCRIPTORS",
    "ستروكتوريدكا_وتيلس_لوجير_لوجير_BOLD": "structuredca.utils.logger.Logger.BOLD",
    "ستروكتوريدكا_وتيلس_لوجير_لوجير_ENDC": "structuredca.utils.logger.Logger.ENDC",
    "ستروكتوريدكا_وتيلس_لوجير_لوجير_FAIL": "structuredca.utils.logger.Logger.FAIL",
    "ستروكتوريدكا_وتيلس_لوجير_لوجير_هيدير": "structuredca.utils.logger.Logger.HEADER",
    "ستروكتوريدكا_وتيلس_لوجير_لوجير_وارنينج_2": "structuredca.utils.logger.Logger.WARNING",
    "ستروكتوريدكا_وتيلس_لوجير_لوجير_وكبلوي": "structuredca.utils.logger.Logger.OKBLUE",
    "ستروكتوريدكا_وتيلس_لوجير_لوجير_وكجرين": "structuredca.utils.logger.Logger.OKGREEN",
    "ستروكتوريدكا_وتيلس_لوجير_لوجير_وكسيان": "structuredca.utils.logger.Logger.OKCYAN",
    "ستروكتوريدكا_وتيلس_لوجير_لوجير_ونديرلين": "structuredca.utils.logger.Logger.UNDERLINE",
}

IMPORT_MODULES = ['structuredca', 'structuredca.aligner.linear_extrapolation', 'structuredca.aligner.structure_sequence_alignment', 'structuredca.cli', 'structuredca.dca_model.data_structures.sparse_J', 'structuredca.dca_model.data_structures.sparse_matrix', 'structuredca.dca_model.dca_model', 'structuredca.dca_model.dca_solvers.dca_solver', 'structuredca.dca_model.dca_solvers.plmdca.plmdca', 'structuredca.dca_model.gauge', 'structuredca.sequence.amino_acid', 'structuredca.sequence.fasta_reader', 'structuredca.sequence.msa', 'structuredca.sequence.mutation', 'structuredca.sequence.pairwise_alignment', 'structuredca.sequence.sequence', 'structuredca.structure.residue', 'structuredca.structure.rsa_io', 'structuredca.structure.structure', 'structuredca.structure.structure_reader', 'structuredca.structuredca', 'structuredca.utils.logger', 'structuredca.utils.utils']
IMPORT_CHECK = r"(?<![\w.])(?:structuredca)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STRUCTUREDCA_HELP = [
    "# structuredca - مكتبة structuredca للغة APL",
]

_STRUCTUREDCA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _structuredca_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STRUCTUREDCA_CONSTS:
        return STRUCTUREDCA_CONSTS[word]
    if word in STRUCTUREDCA_FUNCS:
        return STRUCTUREDCA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STRUCTUREDCA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STRUCTUREDCA_TOKEN.sub(_structuredca_replace, text)
