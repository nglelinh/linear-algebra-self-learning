# Reel Manim cho khoá Đại số tuyến tính (1080x1920, 30 fps, nền tối)

Nguồn của các mục `### Video ngắn` trong bài học. Video nằm ở `public/videos/reels/<slug>_vi.mp4`.
Chỉ render trên máy dựng của Linh (môi trường `~/teaching/.venv-manim`, Manim CE 0.22). Máy không có `dvisvgm`/LaTeX và không có
font DejaVu: mọi chữ dùng `Text` với Arial / Times New Roman, không dùng `MathTex`.

- `common.py`: cấu hình 9x16 đơn vị, màu và hàm tiện ích (từ skill `course-manim-reel`).
- `fx_glow.py`: bút phát sáng, vệt sao chổi, chớp đồng bộ (bản của khoá Tô-pô, đã sửa `format=gbrp` cho bloom).
- Cảnh 3D (không gian cột, hình chiếu, khối lập phương): sao chép `fx3d.py` từ `topology-self-learning/manim/reels/` khi bắt đầu làm.

Danh sách reel đề xuất nằm trong `PLAN.md` mục 7. Mọi số trong cảnh tính bằng NumPy và `assert`; bản đầu im lặng,
lời dẫn lưu trong `vo_scripts_<tên>.py`.

| scene file | class | slug | bài |
|---|---|---|---|
| `complex_rotation.py` | `ComplexRotation` | `complex-rotation` | 00-02 |
| `linear_combination_span.py` | `LinearCombinationSpan` | `linear-combination-span` | 01-04, 01-05 |
| `dot_product_shadow.py` | `DotProductShadow` | `dot-product-shadow` | 01-02 |
| `row_column_picture.py` | `RowColumnPicture` | `row-column-picture` | 02-01 |
| `pivot_rounding.py` | `PivotRounding` | `pivot-rounding` | 02-06 |
| `composition_grid.py` | `CompositionGrid` | `composition-grid` | 03-02 |
| `inverse_rewind.py` | `InverseRewind` | `inverse-rewind` | 03-03 |
| `determinant_area.py` | `DeterminantArea` | `determinant-area` | 04-01, 04-05 |
| `change_of_basis.py` | `ChangeOfBasis` | `change-of-basis` | 05-06 |
| `basis_images_columns.py` | `BasisImagesColumns` | `basis-images-columns` | 06-02, 06-06 |
| `column_space_3d.py` | `ColumnSpace3D` | `column-space-3d` | 05-04 |
| `rank_nullity_3d.py` | `RankNullity3D` | `rank-nullity-3d` | 06-03 |
| `projection_3d.py` | `Projection3D` | `projection-3d` | 07-04 |
| `gram_schmidt_steps.py` | `GramSchmidtSteps` | `gram-schmidt-steps` | 07-05 |
| `least_squares_two_views.py` | `LeastSquaresTwoViews` | `least-squares-two-views` | 08-01 |
| `eigen_directions.py` | `EigenDirections` | `eigen-directions` | 09-01 |
| `fibonacci_power.py` | `FibonacciPower` | `fibonacci-power` | 09-06 |
| `quadratic_form_ellipse.py` | `QuadraticFormEllipse` | `quadratic-form-ellipse` | 10-03 |
| `svd_three_steps.py` | `SvdThreeSteps` | `svd-three-steps` | 11-01 |
| `pca_rotating_axis.py` | `PcaRotatingAxis` | `pca-rotating-axis` | 11-05 |
| `pca_covariance_eigen.py` | `PcaCovarianceEigen` | `pca-covariance-eigen` | 11-05 |
| `homogeneous_lift.py` | `HomogeneousLift` | `homogeneous-lift` | 12-01 |
| `markov_stationary.py` | `MarkovStationary` | `markov-stationary` | 13-02 |
| `perspective_cube.py` | `PerspectiveCube` | `perspective-cube` | 12-03 |
| `pagerank_bubbles.py` | `PageRankBubbles` | `pagerank-bubbles` | 13-04 |
| `cosine_embedding.py` | `CosineEmbedding` | `cosine-embedding` | 14-01 |
| `layer_warps_grid.py` | `LayerWarpsGrid` | `layer-warps-grid` | 14-03 |

## Lồng tiếng (`vo/`, từ template)
Pipeline giống khoá Toán rời rạc: `vo/narration.py` chứa lời dẫn (`REELS`), `python vo/reel_vo.py probe|plan|mux <tên>`,
`vo/gm.sh <tên>` (Gemini, thoát 9 khi hết hạn mức), `vo/freeze.py`, `vo/shift_beats.py`, `vo/run_reel.sh`.
Khoá API ở `~/.config/gemini/tts.env` trên máy dựng: không in, không commit. Chi tiết: README của `course-self-learning-template/manim/reels`.
| `la_0001_sets_maps_equivalence.py` | `SetsMapsEquivalence` | `la-0001-sets-maps-equivalence` | 00-01 |
| `la_0003_numpy_vs_sympy.py` | `NumPyVsSymPyMatrices` | `la-0003-numpy-vs-sympy` | 00-03 |
| `la_0101_vectors_in_rn.py` | `VectorsInRn` | `la-0101-vectors-in-rn` | 01-01 |
| `la_0103_lines_and_planes.py` | `LinesAndPlanes` | `la-0103-lines-and-planes` | 01-03 |
| `la_0202_row_operations.py` | `ElementaryRowOperations` | `la-0202-row-operations` | 02-02 |
| `la_0203_gauss_jordan.py` | `GaussJordanElimination` | `la-0203-gauss-jordan` | 02-03 |
| `la_0204_rank_solutions.py` | `RankAndSolutions` | `la-0204-rank-solutions` | 02-04 |
| `la_0205_homogeneous_general.py` | `HomogeneousGeneralSolution` | `la-0205-homogeneous-general` | 02-05 |
| `la_0301_matrix_operations.py` | `MatrixOperations` | `la-0301-matrix-operations` | 03-01 |
| `la_0305_transpose_symmetric_block.py` | `TransposeSymmetricBlock` | `la-0305-transpose-symmetric-block` | 03-05 |
| `la_0306_strassen_fast_matmul.py` | `StrassenFastMatmul` | `la-0306-strassen-fast-matmul` | 03-06 |
| `la_0403_laplace_adjugate.py` | `LaplaceAdjugate` | `la-0403-laplace-adjugate` | 04-03 |
| `la_0404_cramers_rule.py` | `CramersRule` | `la-0404-cramers-rule` | 04-04 |
| `la_0501_vector_spaces.py` | `VectorSpaces` | `la-0501-vector-spaces` | 05-01 |
| `la_0502_subspaces.py` | `Subspaces` | `la-0502-subspaces` | 05-02 |
| `la_0601_linear_maps_intro.py` | `LinearMapsIntro` | `la-0601-linear-maps-intro` | 06-01 |
| `la_0604_composition_inverse_isomorphism.py` | `CompositionInverseIsomorphism` | `la-0604-composition-inverse-isomorphism` | 06-04 |
| `la_0701_inner_product_and_norm.py` | `InnerProductAndNorm` | `la-0701-inner-product-and-norm` | 07-01 |
| `la_0702_cauchy_schwarz_and_angle.py` | `CauchySchwarzAndAngle` | `la-0702-cauchy-schwarz-and-angle` | 07-02 |
| `la_0503_basis_and_dimension.py` | `BasisAndDimension` | `la-0503-basis-and-dimension` | 05-03 |
| `la_0505_rank_nullity_theorem.py` | `RankNullityTheorem` | `la-0505-rank-nullity-theorem` | 05-05 |
| `la_0507_polynomial_function_spaces.py` | `PolynomialFunctionSpaces` | `la-0507-polynomial-function-spaces` | 05-07 |
| `la-0703-orthogonal-sets-complement` | `la_0703_orthogonal_sets_complement.py` | `OrthogonalSetsComplement` | `07_03_Ho_Truc_Giao_Va_Phan_Bu_Truc_Giao.md` |
| `la-0706-qr-factorization` | `la_0706_qr_factorization.py` | `QRFactorization` | `07_06_Phan_Ra_QR.md` |
| `la-0707-orthogonal-matrices-rotations-reflections` | `la_0707_orthogonal_matrices_rotations_reflections.py` | `OrthogonalMatricesRotationsReflections` | `07_07_Ma_Tran_Truc_Giao_Phep_Quay_Va_Phan_Xa.md` |
| `la-0802-normal-equations` | `la_0802_normal_equations.py` | `NormalEquations` | `08_02_Phuong_Trinh_Chuan.md` |
| `la_0803_linear_regression_poly_fit.py` | `LinearRegressionPolyFit` | `la-0803-linear-regression-poly-fit` | 08-03 |
| `la_0804_qr_least_squares.py` | `QRLeastSquares` | `la-0804-qr-least-squares` | 08-04 |
| `la_0805_condition_number_ridge.py` | `ConditionNumberRidge` | `la-0805-condition-number-ridge` | 08-05 |
| `la_0902_characteristic_polynomial.py` | `CharacteristicPolynomial` | `la-0902-characteristic-polynomial` | 09-02 |
| `la_0903_eigenspaces_and_multiplicity.py` | `EigenspacesAndMultiplicity` | `la-0903-eigenspaces-and-multiplicity` | 09-03 |
| `la_0905_complex_eigenvalues_rotation.py` | `ComplexEigenvaluesRotation` | `la-0905-complex-eigenvalues-rotation` | 09-05 |
| `la_0907_linear_odes.py` | `LinearODEs` | `la-0907-linear-odes` | 09-07 |
| `la_0908_cayley_hamilton_jordan.py` | `CayleyHamiltonJordan` | `la-0908-cayley-hamilton-jordan` | 09-08 |
| `la_1001_spectral_theorem_symmetric.py` | `SpectralTheoremSymmetric` | `la-1001-spectral-theorem-symmetric` | 10-01 |
| `la_1002_orthogonal_diagonalization.py` | `OrthogonalDiagonalization` | `la-1002-orthogonal-diagonalization` | 10-02 |
| `la_1004_positive_definite.py` | `PositiveDefinite` | `la-1004-positive-definite` | 10-04 |
| `la_1005_sylvester_cholesky.py` | `SylvesterCholesky` | `la-1005-sylvester-cholesky` | 10-05 |
| `la_1006_rayleigh_quotient.py` | `RayleighQuotient` | `la-1006-rayleigh-quotient` | 10-06 |
| `la_1102_computing_svd.py` | `ComputingSVD` | `la-1102-computing-svd` | 11-02 |
| `la_1103_low_rank_eckart_young.py` | `LowRankEckartYoung` | `la-1103-low-rank-eckart-young` | 11-03 |
| `la_1104_pseudoinverse.py` | `Pseudoinverse` | `la-1104-pseudoinverse` | 11-04 |
| `la_1106_svd_image_compression_denoising.py` | `SVDImageCompressionDenoising` | `la-1106-svd-image-compression-denoising` | 11-06 |
| `la_1202_rotations_in_r3.py` | `RotationsInR3` | `la-1202-rotations-in-r3` | 12-02 |
| `la-1204-transform-order-pvm` | `la_1204_transform_order_pvm.py` | `TransformOrderPVM` | `2026-01-12-12_04_Chuoi_Bien_Doi_Va_Thu_Tu_Nhan_Ma_Tran.md` |
| `la-1301-markov-chains` | `la_1301_markov_chains.py` | `MarkovChains` | `2026-01-13-13_01_Chuoi_Markov_Va_Ma_Tran_Chuyen.md` |
| `la-1303-markov-convergence-lambda2` | `la_1303_markov_convergence_lambda2.py` | `MarkovConvergenceLambda2` | `2026-01-13-13_03_Toc_Do_Hoi_Tu_Va_Tri_Rieng_Thu_Hai.md` |
| `la-1402-matrix-linear-regression` | `la_1402_matrix_linear_regression.py` | `MatrixLinearRegression` | `2026-01-14-14_02_Hoi_Quy_Tuyen_Tinh_Duoi_Dang_Ma_Tran.md` |
| `la-1404-matrix-factorization-recsys` | `la_1404_matrix_factorization_recsys.py` | `MatrixFactorizationRecsys` | `2026-01-14-14_04_He_Goi_Y_Bang_Phan_Ra_Ma_Tran.md` |
| `la-1405-tensors-shapes-einsum` | `la_1405_tensors_shapes_einsum.py` | `TensorsShapesEinsum` | `2026-01-14-14_05_Tensor_Va_Hinh_Dang_Du_Lieu.md` |
