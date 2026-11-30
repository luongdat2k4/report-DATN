# Tổng quan nghiên cứu: Công thức và hệ phương trình toán-lý trong dự báo thời tiết hiện đại

## 1. Bối cảnh chung của dự báo thời tiết bằng số

Dự báo thời tiết bằng số, hay Numerical Weather Prediction (NWP), mô phỏng khí quyển như một hệ chất lưu quay, nén được, có trao đổi nhiệt, ẩm, bức xạ, ma sát và chuyển pha của nước. Về mặt toán học, lõi động lực học của mô hình thời tiết giải một dạng của các phương trình Navier-Stokes trên Trái Đất quay, kết hợp với các phương trình bảo toàn khối lượng, năng lượng, hơi nước và phương trình trạng thái khí lý tưởng.

Trong thực tế, không mô hình nào giải trực tiếp mọi quá trình vật lý từ kích thước giọt mây vài micromet đến sóng Rossby hàng nghìn kilomet. Vì vậy NWP gồm hai phần chính:

- **Động lực học khí quyển**: giải hệ phương trình cốt lõi trên lưới không gian-thời gian.
- **Vật lý tham số hóa**: mô tả các quá trình dưới lưới như mây, đối lưu, nhiễu loạn, bức xạ, bề mặt đất, đại dương và vi vật lý mây.

---

## 2. Hệ phương trình cốt lõi: Primitive Equations

Primitive Equations là hệ phương trình nền tảng của khí tượng động lực. Chúng thường được viết trong hệ tọa độ quay cùng Trái Đất, với các giả thiết xấp xỉ như:

- Khí quyển là chất lưu liên tục.
- Thành phần khí khô và hơi nước được trộn tương đối tốt ở quy mô lưới.
- Gia tốc thẳng đứng có thể bị bỏ qua trong mô hình thủy tĩnh, hoặc được giữ lại trong mô hình phi thủy tĩnh.
- Các quá trình nhỏ hơn độ phân giải được đưa vào qua các hạng nguồn, khuếch tán hoặc tham số hóa.

### 2.1 Phương trình động lượng: Navier-Stokes trong hệ quy chiếu quay

Dạng vector tổng quát cho khí quyển quay:

$$
\frac{D\mathbf{v}}{Dt}
+ 2\boldsymbol{\Omega}\times\mathbf{v}
= -\frac{1}{\rho}\nabla p
+ \mathbf{g}
+ \mathbf{F}_{\mathrm{fric}}
$$

Trong đó:

- $\mathbf{v}=(u,v,w)$: vector vận tốc gió theo ba phương không gian.
- $u, v, w$: thành phần gió theo phương đông-tây, bắc-nam và thẳng đứng.
- $\frac{D}{Dt}=\frac{\partial}{\partial t}+\mathbf{v}\cdot\nabla$: đạo hàm vật chất, mô tả biến đổi đi theo phần tử khí.
- $\boldsymbol{\Omega}$: vector vận tốc góc quay của Trái Đất.
- $2\boldsymbol{\Omega}\times\mathbf{v}$: gia tốc Coriolis do hệ quy chiếu quay.
- $\rho$: mật độ không khí.
- $p$: áp suất khí quyển.
- $-\frac{1}{\rho}\nabla p$: lực gradient áp suất trên một đơn vị khối lượng.
- $\mathbf{g}$: gia tốc trọng trường.
- $\mathbf{F}_{\mathrm{fric}}$: lực ma sát, khuếch tán rối hoặc lực cản bề mặt được tham số hóa.

Ở quy mô synoptic, phương trình động lượng ngang thường viết:

$$
\frac{Du}{Dt} - fv
= -\frac{1}{\rho}\frac{\partial p}{\partial x} + F_u
$$

$$
\frac{Dv}{Dt} + fu
= -\frac{1}{\rho}\frac{\partial p}{\partial y} + F_v
$$

Trong đó:

- $x, y$: tọa độ ngang theo hướng đông và bắc.
- $f=2\Omega\sin\varphi$: tham số Coriolis tại vĩ độ $\varphi$.
- $F_u, F_v$: các hạng ma sát, khuếch tán và lực dưới lưới theo hai phương ngang.

Ý nghĩa vật lý:

- Gradient áp suất làm không khí chuyển động từ vùng áp cao sang áp thấp.
- Coriolis làm lệch hướng chuyển động, tạo cân bằng địa chuyển ở quy mô lớn.
- Ma sát bề mặt làm gió cắt qua đường đẳng áp, đóng vai trò quan trọng trong lớp biên khí quyển.

Trong mô hình thủy tĩnh, phương trình động lượng thẳng đứng được thay bằng cân bằng thủy tĩnh:

$$
\frac{\partial p}{\partial z} = -\rho g
$$

Trong đó:

- $z$: độ cao hình học.
- $g$: độ lớn gia tốc trọng trường.

Ý nghĩa vật lý: áp suất giảm theo độ cao vì cột không khí phía trên ngày càng nhỏ. Xấp xỉ thủy tĩnh rất tốt cho quy mô lớn, nhưng không đủ cho đối lưu mạnh, bão, dòng lên xuống hẹp hoặc mô hình độ phân giải kilomet. Khi đó mô hình phi thủy tĩnh giữ phương trình:

$$
\frac{Dw}{Dt}
= -\frac{1}{\rho}\frac{\partial p}{\partial z} - g + F_w
$$

Trong đó $F_w$ là các hạng ma sát và khuếch tán theo phương thẳng đứng.

### 2.2 Bảo toàn khối lượng: phương trình liên tục

Dạng đầy đủ cho chất lưu nén được:

$$
\frac{\partial \rho}{\partial t} + \nabla\cdot(\rho\mathbf{v}) = 0
$$

Trong đó:

- $\frac{\partial \rho}{\partial t}$: biến thiên mật độ tại một điểm cố định.
- $\nabla\cdot(\rho\mathbf{v})$: hội tụ hoặc phân kỳ thông lượng khối lượng.

Dạng theo đạo hàm vật chất:

$$
\frac{D\rho}{Dt} + \rho\nabla\cdot\mathbf{v}=0
$$

Ý nghĩa vật lý:

- Nếu không khí hội tụ, $\nabla\cdot\mathbf{v}<0$, mật độ có xu hướng tăng hoặc khối khí bị đẩy lên.
- Nếu không khí phân kỳ, $\nabla\cdot\mathbf{v}>0$, mật độ giảm hoặc cột khí bị kéo giãn.

Trong nhiều mô hình khí tượng, phương trình liên tục được viết theo tọa độ áp suất. Khi dùng áp suất $p$ làm tọa độ thẳng đứng, vận tốc thẳng đứng là:

$$
\omega = \frac{Dp}{Dt}
$$

Và phương trình liên tục có dạng:

$$
\frac{\partial u}{\partial x}
+ \frac{\partial v}{\partial y}
+ \frac{\partial \omega}{\partial p}
=0
$$

Trong đó:

- $\omega$: vận tốc thẳng đứng theo tọa độ áp suất, đơn vị Pa/s.
- $\omega<0$: chuyển động đi lên, vì áp suất giảm khi phần tử khí lên cao.
- $\omega>0$: chuyển động đi xuống.

### 2.3 Phương trình nhiệt động lực học

Một dạng phổ biến dùng nhiệt độ thế vị $\theta$:

$$
\frac{D\theta}{Dt}
= \frac{\theta}{T c_p} \dot{q}
+ S_\theta
$$

Trong đó:

- $\theta$: nhiệt độ thế vị, tức nhiệt độ mà phần tử khí có nếu được đưa đoạn nhiệt về áp suất chuẩn $p_0$.
- $T$: nhiệt độ tuyệt đối.
- $c_p$: nhiệt dung riêng của không khí ở áp suất không đổi.
- $\dot{q}$: tốc độ gia nhiệt phi đoạn nhiệt trên một đơn vị khối lượng, gồm bức xạ, ngưng kết, bay hơi, trao đổi nhiệt bề mặt.
- $S_\theta$: các hạng khuếch tán hoặc tham số hóa bổ sung.

Nhiệt độ thế vị được định nghĩa:

$$
\theta = T\left(\frac{p_0}{p}\right)^\kappa
$$

Trong đó:

- $p_0$: áp suất chuẩn, thường lấy $1000\ \mathrm{hPa}$.
- $\kappa=R_d/c_p$.
- $R_d$: hằng số khí riêng của không khí khô.

Ý nghĩa vật lý:

- Trong chuyển động đoạn nhiệt khô, $\theta$ gần như được bảo toàn.
- Gradient thẳng đứng của $\theta$ quyết định ổn định tĩnh của khí quyển.
- Nếu $\frac{\partial \theta}{\partial z}>0$, khí quyển ổn định khô.

Dạng dùng nhiệt độ:

$$
c_p\frac{DT}{Dt}
- \frac{1}{\rho}\frac{Dp}{Dt}
= \dot{q}
$$

Phương trình này diễn tả định luật thứ nhất nhiệt động lực học: nhiệt cấp vào làm tăng nội năng hoặc sinh công giãn nở.

### 2.4 Phương trình trạng thái khí lý tưởng

Với không khí khô:

$$
p = \rho R_d T
$$

Trong đó:

- $p$: áp suất.
- $\rho$: mật độ.
- $R_d \approx 287\ \mathrm{J\,kg^{-1}\,K^{-1}}$: hằng số khí riêng cho không khí khô.
- $T$: nhiệt độ tuyệt đối.

Với không khí ẩm, thường dùng nhiệt độ ảo $T_v$:

$$
p = \rho R_d T_v
$$

$$
T_v = T(1+0.61q_v)
$$

Trong đó:

- $T_v$: nhiệt độ ảo, nhiệt độ mà không khí khô cần có để có cùng mật độ với không khí ẩm ở cùng áp suất.
- $q_v$: tỉ lệ trộn hoặc độ ẩm riêng của hơi nước, tùy quy ước mô hình.

Ý nghĩa vật lý:

- Hơi nước nhẹ hơn không khí khô, nên không khí ẩm có mật độ nhỏ hơn.
- $T_v$ giúp đưa hiệu ứng nổi do ẩm vào động lực học khí quyển.

### 2.5 Phương trình độ ẩm và các chất thủy ngưng

Phương trình vận chuyển hơi nước:

$$
\frac{Dq_v}{Dt}
= S_{q_v} + D_{q_v}
$$

Trong đó:

- $q_v$: độ ẩm riêng hoặc tỉ lệ trộn hơi nước.
- $S_{q_v}$: nguồn hoặc bể hơi nước do bay hơi, ngưng kết, lắng đọng, băng hóa.
- $D_{q_v}$: khuếch tán rối và khuếch tán số.

Với nước mây, mưa, băng hoặc tuyết, mô hình thường dùng các phương trình dạng:

$$
\frac{\partial q_x}{\partial t}
+ \nabla\cdot(q_x\mathbf{v})
= P_x - L_x - \frac{\partial}{\partial z}(V_x q_x)
+ D_x
$$

Trong đó:

- $q_x$: tỉ lệ trộn của một loại thủy ngưng, ví dụ nước mây $q_c$, mưa $q_r$, băng mây $q_i$, tuyết $q_s$, graupel $q_g$.
- $P_x$: các quá trình tạo ra loại hạt $x$.
- $L_x$: các quá trình làm mất loại hạt $x$.
- $V_x$: vận tốc rơi tương đối của hạt.
- $D_x$: khuếch tán hoặc trộn rối.

---

## 3. Các phương trình vi mô và thực nghiệm

### 3.1 Vi vật lý mây

Mô hình vi vật lý mây mô tả chuyển pha và chuyển đổi giữa hơi nước, nước lỏng, băng và mưa. Một phương trình cân bằng hơi-nước mây đơn giản có thể viết:

$$
\frac{Dq_v}{Dt} = -C + E
$$

$$
\frac{Dq_c}{Dt} = C - A - R
$$

Trong đó:

- $q_v$: hơi nước.
- $q_c$: nước mây.
- $C$: tốc độ ngưng kết hơi nước thành nước mây.
- $E$: tốc độ bay hơi.
- $A$: tự chuyển đổi nước mây thành mưa.
- $R$: thu gom bởi giọt mưa hoặc các quá trình mất nước mây khác.

Trong sơ đồ bulk microphysics một moment, mô hình dự báo khối lượng trộn $q_x$. Trong sơ đồ hai moment, mô hình dự báo thêm nồng độ số hạt $N_x$:

$$
\frac{DN_x}{Dt}
= S_{N_x} + D_{N_x}
$$

Trong đó:

- $N_x$: nồng độ số hạt của loại thủy ngưng $x$.
- $S_{N_x}$: nguồn và bể số hạt do tạo mầm, kết tụ, vỡ giọt, đóng băng.

Các sơ đồ hai moment mô tả phổ kích thước hạt tốt hơn, nhưng tốn chi phí tính toán hơn.

### 3.2 Bức xạ mặt trời và bức xạ hồng ngoại

Năng lượng bức xạ đi qua khí quyển thường được mô tả bằng phương trình truyền bức xạ:

$$
\frac{dI_\lambda}{ds}
= -k_\lambda \rho I_\lambda
+ j_\lambda
$$

Trong đó:

- $I_\lambda$: cường độ bức xạ tại bước sóng $\lambda$.
- $s$: quãng đường truyền tia.
- $k_\lambda$: hệ số hấp thụ theo khối lượng.
- $\rho$: mật độ môi trường.
- $j_\lambda$: phát xạ hoặc tán xạ thêm vào chùm tia.

Nếu bỏ qua phát xạ và tán xạ, định luật Beer-Lambert cho bức xạ mặt trời:

$$
I = I_0 e^{-\tau}
$$

Trong đó:

- $I_0$: bức xạ tới ở đỉnh khí quyển hoặc trước lớp hấp thụ.
- $I$: bức xạ còn lại sau khi đi qua khí quyển.
- $\tau$: độ dày quang học.

Cân bằng năng lượng bề mặt thường viết:

$$
R_n = SW_\downarrow - SW_\uparrow + LW_\downarrow - LW_\uparrow
$$

Trong đó:

- $R_n$: bức xạ thuần tại bề mặt.
- $SW_\downarrow, SW_\uparrow$: bức xạ sóng ngắn đi xuống và phản xạ đi lên.
- $LW_\downarrow, LW_\uparrow$: bức xạ sóng dài đi xuống và phát xạ đi lên.

Phát xạ sóng dài của bề mặt thường xấp xỉ bằng định luật Stefan-Boltzmann:

$$
LW_\uparrow = \epsilon \sigma T_s^4
$$

Trong đó:

- $\epsilon$: độ phát xạ của bề mặt.
- $\sigma$: hằng số Stefan-Boltzmann.
- $T_s$: nhiệt độ bề mặt.

### 3.3 Phương trình Clausius-Clapeyron

Clausius-Clapeyron mô tả sự thay đổi áp suất hơi bão hòa theo nhiệt độ:

$$
\frac{de_s}{dT}
= \frac{L_v e_s}{R_v T^2}
$$

Trong đó:

- $e_s$: áp suất hơi nước bão hòa.
- $T$: nhiệt độ tuyệt đối.
- $L_v$: nhiệt ẩn hóa hơi.
- $R_v$: hằng số khí riêng của hơi nước.

Một nghiệm xấp xỉ khi $L_v$ không đổi:

$$
e_s(T)
= e_{s0}\exp\left[
\frac{L_v}{R_v}
\left(\frac{1}{T_0}-\frac{1}{T}\right)
\right]
$$

Trong đó:

- $e_{s0}$: áp suất hơi bão hòa tại nhiệt độ chuẩn $T_0$.
- $T_0$: nhiệt độ chuẩn, thường gần $273.15\ \mathrm{K}$.

Ý nghĩa vật lý:

- Không khí ấm chứa được nhiều hơi nước hơn rất mạnh theo hàm mũ.
- Quy luật này chi phối mưa cực đoan, đối lưu sâu, độ ẩm tương đối và hồi tiếp hơi nước trong khí hậu.

### 3.4 Công thức Magnus và điểm sương

Công thức Magnus xấp xỉ áp suất hơi bão hòa trên nước lỏng:

$$
e_s(T_c)
= 6.112 \exp\left(\frac{aT_c}{b+T_c}\right)
$$

Trong đó:

- $e_s$: áp suất hơi bão hòa, đơn vị hPa.
- $T_c$: nhiệt độ theo độ C.
- $a, b$: hằng số thực nghiệm, thường dùng $a=17.62$, $b=243.12^\circ\mathrm{C}$ cho nước lỏng.

Từ nhiệt độ và độ ẩm tương đối, điểm sương $T_d$ có thể tính:

$$
\gamma(T_c,RH)
= \ln\left(\frac{RH}{100}\right)
+ \frac{aT_c}{b+T_c}
$$

$$
T_d
= \frac{b\gamma(T_c,RH)}{a-\gamma(T_c,RH)}
$$

Trong đó:

- $RH$: độ ẩm tương đối, đơn vị phần trăm.
- $T_d$: nhiệt độ điểm sương theo độ C.
- $\gamma$: hàm trung gian của công thức Magnus.

Ý nghĩa vật lý:

- Điểm sương là nhiệt độ cần làm lạnh không khí, ở áp suất gần như không đổi, để hơi nước đạt bão hòa.
- Khi $T_c$ gần $T_d$, không khí gần bão hòa, dễ hình thành sương mù, mây thấp hoặc ngưng tụ.

### 3.5 Heat Index

Heat Index ước lượng cảm giác nóng của cơ thể người khi kết hợp nhiệt độ và độ ẩm. Một dạng thực nghiệm phổ biến dùng nhiệt độ Fahrenheit:

$$
\begin{aligned}
HI =\ & -42.379
+ 2.04901523T
+ 10.14333127RH \\
& - 0.22475541TRH
- 0.00683783T^2
- 0.05481717RH^2 \\
& + 0.00122874T^2RH
+ 0.00085282TRH^2
- 0.00000199T^2RH^2
\end{aligned}
$$

Trong đó:

- $HI$: chỉ số nóng, đơn vị $^\circ\mathrm{F}$.
- $T$: nhiệt độ không khí, đơn vị $^\circ\mathrm{F}$.
- $RH$: độ ẩm tương đối, đơn vị phần trăm.

Ý nghĩa vật lý:

- Độ ẩm cao làm mồ hôi bay hơi kém, giảm khả năng làm mát của cơ thể.
- Vì vậy hai ngày có cùng nhiệt độ không khí có thể có cảm giác nóng rất khác nhau.

### 3.6 Wind Chill

Wind Chill ước lượng cảm giác lạnh khi có gió, thường dùng cho nhiệt độ Fahrenheit và tốc độ gió mph:

$$
WC = 35.74 + 0.6215T - 35.75V^{0.16}
+ 0.4275TV^{0.16}
$$

Trong đó:

- $WC$: chỉ số lạnh gió, đơn vị $^\circ\mathrm{F}$.
- $T$: nhiệt độ không khí, đơn vị $^\circ\mathrm{F}$.
- $V$: tốc độ gió ở độ cao chuẩn, đơn vị mph.

Ý nghĩa vật lý:

- Gió tăng trao đổi nhiệt đối lưu giữa da và môi trường.
- Khi trời lạnh, gió mạnh làm cơ thể mất nhiệt nhanh hơn nhiệt độ không khí tĩnh.

---

## 4. Đồng hóa dữ liệu trong NWP

Đồng hóa dữ liệu kết hợp dự báo nền của mô hình với quan trắc từ vệ tinh, radar, trạm mặt đất, radiosonde, máy bay, phao biển và các nguồn khác. Mục tiêu là tạo trạng thái ban đầu tốt nhất cho dự báo.

Ký hiệu chung:

- $\mathbf{x}$: vector trạng thái khí quyển, gồm gió, nhiệt độ, áp suất, độ ẩm và biến bề mặt.
- $\mathbf{x}_b$: trạng thái nền, thường là dự báo ngắn hạn trước đó.
- $\mathbf{y}$: vector quan trắc.
- $\mathcal{H}$: toán tử quan trắc, ánh xạ trạng thái mô hình sang không gian quan trắc.
- $\mathbf{B}$: ma trận hiệp phương sai sai số nền.
- $\mathbf{R}$: ma trận hiệp phương sai sai số quan trắc.

### 4.1 3D-Var như nền tảng

Hàm mục tiêu 3D-Var:

$$
J(\mathbf{x})
= \frac{1}{2}(\mathbf{x}-\mathbf{x}_b)^T
\mathbf{B}^{-1}
(\mathbf{x}-\mathbf{x}_b)
+ \frac{1}{2}
(\mathbf{y}-\mathcal{H}(\mathbf{x}))^T
\mathbf{R}^{-1}
(\mathbf{y}-\mathcal{H}(\mathbf{x}))
$$

Trong đó:

- Thành phần thứ nhất phạt sai khác giữa phân tích và nền.
- Thành phần thứ hai phạt sai khác giữa mô hình sau ánh xạ quan trắc và quan trắc thật.
- Nghiệm phân tích $\mathbf{x}_a$ là trạng thái làm cực tiểu $J(\mathbf{x})$.

### 4.2 4D-Var

4D-Var mở rộng 3D-Var bằng cách dùng thông tin quan trắc trong một cửa sổ thời gian. Trạng thái ban đầu $\mathbf{x}_0$ được tối ưu sao cho quỹ đạo mô hình phù hợp quan trắc tại nhiều thời điểm.

$$
J(\mathbf{x}_0)
= \frac{1}{2}(\mathbf{x}_0-\mathbf{x}_b)^T
\mathbf{B}^{-1}
(\mathbf{x}_0-\mathbf{x}_b)
+ \frac{1}{2}
\sum_{i=0}^{N}
\left[
\mathbf{y}_i-\mathcal{H}_i(\mathbf{x}_i)
\right]^T
\mathbf{R}_i^{-1}
\left[
\mathbf{y}_i-\mathcal{H}_i(\mathbf{x}_i)
\right]
$$

Với ràng buộc mô hình:

$$
\mathbf{x}_i = \mathcal{M}_{0\rightarrow i}(\mathbf{x}_0)
$$

Trong đó:

- $\mathbf{x}_0$: trạng thái ban đầu cần tìm.
- $\mathbf{x}_i$: trạng thái mô hình tại thời điểm $t_i$.
- $\mathcal{M}_{0\rightarrow i}$: toán tử mô hình đưa trạng thái từ $t_0$ đến $t_i$.
- $\mathbf{y}_i$: quan trắc tại thời điểm $t_i$.
- $\mathcal{H}_i$: toán tử quan trắc tại thời điểm $t_i$.
- $\mathbf{R}_i$: ma trận sai số quan trắc tại thời điểm $t_i$.

Ý nghĩa:

- 4D-Var dùng động lực học của mô hình để truyền thông tin quan trắc theo thời gian.
- Quan trắc vệ tinh và radar không cần trùng đúng thời điểm phân tích; chúng vẫn đóng góp qua cửa sổ đồng hóa.
- Tối ưu hóa thường cần mô hình tiếp tuyến tuyến tính và mô hình liên hợp, làm chi phí phát triển và vận hành rất cao.

Gradient của hàm mục tiêu có dạng khái quát:

$$
\nabla J
= \mathbf{B}^{-1}(\mathbf{x}_0-\mathbf{x}_b)
- \sum_{i=0}^{N}
\mathbf{M}_{0\rightarrow i}^T
\mathbf{H}_i^T
\mathbf{R}_i^{-1}
\left[
\mathbf{y}_i-\mathcal{H}_i(\mathbf{x}_i)
\right]
$$

Trong đó:

- $\mathbf{M}_{0\rightarrow i}$: tuyến tính hóa của mô hình $\mathcal{M}_{0\rightarrow i}$.
- $\mathbf{H}_i$: tuyến tính hóa của toán tử quan trắc $\mathcal{H}_i$.
- Dấu $T$ chỉ ma trận chuyển vị, tương ứng với mô hình liên hợp khi truyền gradient ngược thời gian.

### 4.3 Ensemble Kalman Filter

EnKF mô tả bất định bằng một tập hợp nhiều thành viên dự báo. Mỗi thành viên là một trạng thái khí quyển khả dĩ.

Dự báo từng thành viên:

$$
\mathbf{x}_{k}^{f,(n)}
= \mathcal{M}_{k-1\rightarrow k}
\left(\mathbf{x}_{k-1}^{a,(n)}\right)
+ \boldsymbol{\eta}_{k}^{(n)}
$$

Trong đó:

- $\mathbf{x}_{k}^{f,(n)}$: thành viên dự báo thứ $n$ tại thời điểm $k$.
- $\mathbf{x}_{k-1}^{a,(n)}$: thành viên phân tích thứ $n$ ở chu kỳ trước.
- $\boldsymbol{\eta}_{k}^{(n)}$: nhiễu mô hình hoặc nhiễu vật lý.

Trung bình ensemble:

$$
\bar{\mathbf{x}}^f
= \frac{1}{N_e}
\sum_{n=1}^{N_e}
\mathbf{x}^{f,(n)}
$$

Ma trận hiệp phương sai nền ước lượng từ ensemble:

$$
\mathbf{P}^f
= \frac{1}{N_e-1}
\sum_{n=1}^{N_e}
\left(\mathbf{x}^{f,(n)}-\bar{\mathbf{x}}^f\right)
\left(\mathbf{x}^{f,(n)}-\bar{\mathbf{x}}^f\right)^T
$$

Trong đó:

- $N_e$: số thành viên ensemble.
- $\mathbf{P}^f$: hiệp phương sai sai số dự báo, thay cho $\mathbf{B}$ tĩnh trong biến phân cổ điển.

Cập nhật Kalman:

$$
\mathbf{x}^a
= \mathbf{x}^f
+ \mathbf{K}
\left[
\mathbf{y}-\mathcal{H}(\mathbf{x}^f)
\right]
$$

$$
\mathbf{K}
= \mathbf{P}^f\mathbf{H}^T
\left(
\mathbf{H}\mathbf{P}^f\mathbf{H}^T
+ \mathbf{R}
\right)^{-1}
$$

Trong đó:

- $\mathbf{x}^a$: trạng thái phân tích sau khi dùng quan trắc.
- $\mathbf{x}^f$: trạng thái dự báo trước khi cập nhật.
- $\mathbf{K}$: ma trận gain Kalman, quyết định trọng số giữa mô hình và quan trắc.
- $\mathbf{H}$: tuyến tính hóa của toán tử quan trắc.
- $\mathbf{R}$: sai số quan trắc.

Ý nghĩa:

- Nếu quan trắc đáng tin cậy, $\mathbf{R}$ nhỏ, gain Kalman lớn hơn và phân tích nghiêng về quan trắc.
- Nếu nền mô hình đáng tin cậy, $\mathbf{P}^f$ nhỏ, cập nhật quan trắc yếu hơn.
- EnKF tự tạo cấu trúc sai số dòng chảy phụ thuộc thời tiết hiện tại, rất hữu ích cho bão, front, đối lưu và dòng tia.

### 4.4 Quan trắc vệ tinh và radar

Vệ tinh thường không đo trực tiếp nhiệt độ hoặc độ ẩm tại từng điểm lưới. Chúng đo bức xạ, nhiệt sáng hoặc phản xạ. Vì vậy toán tử quan trắc phải mô phỏng phép đo:

$$
\mathbf{y}_{sat}
= \mathcal{H}_{rad}(\mathbf{x})
+ \boldsymbol{\epsilon}
$$

Trong đó:

- $\mathbf{y}_{sat}$: quan trắc vệ tinh, ví dụ radiance hoặc brightness temperature.
- $\mathcal{H}_{rad}$: mô hình truyền bức xạ dùng trạng thái khí quyển để tính tín hiệu vệ tinh kỳ vọng.
- $\boldsymbol{\epsilon}$: sai số quan trắc và sai số đại diện.

Radar thời tiết thường cung cấp phản hồi radar và vận tốc xuyên tâm:

$$
V_r
= u\cos\alpha\cos\theta
+ v\sin\alpha\cos\theta
+ w\sin\theta
$$

Trong đó:

- $V_r$: vận tốc xuyên tâm radar.
- $\alpha$: góc phương vị.
- $\theta$: góc nâng.
- $u,v,w$: các thành phần gió trong mô hình.

Radar phản hồi liên hệ với phân bố thủy ngưng theo dạng gần đúng:

$$
Z = \int D^6 N(D)\,dD
$$

Trong đó:

- $Z$: hệ số phản hồi radar.
- $D$: đường kính hạt mưa hoặc hạt thủy ngưng.
- $N(D)$: phân bố kích thước hạt.

Ý nghĩa:

- Radar rất nhạy với hạt lớn vì trọng số $D^6$.
- Một số ít giọt lớn có thể chi phối phản hồi radar, làm bài toán đồng hóa radar trở nên phi tuyến mạnh.

---

## 5. Hạn chế và thách thức

### 5.1 Tính phi tuyến

Hệ phương trình khí quyển chứa các hạng bình lưu phi tuyến:

$$
\mathbf{v}\cdot\nabla\mathbf{v}
$$

và:

$$
\mathbf{v}\cdot\nabla T,\quad
\mathbf{v}\cdot\nabla q_v
$$

Trong đó:

- Bình lưu vận chuyển động lượng, nhiệt và ẩm bởi chính trường gió.
- Tương tác giữa gió, nhiệt, ẩm, mây và bức xạ tạo phản hồi nhiều chiều.

Phi tuyến làm sai số nhỏ ban đầu có thể phát triển nhanh, đặc biệt trong đối lưu, front lạnh, xoáy thuận nhiệt đới và dòng tia.

### 5.2 Lý thuyết hỗn loạn và hiệu ứng cánh bướm

Khí quyển là hệ hỗn loạn tất định: nếu biết chính xác trạng thái ban đầu và phương trình, tương lai là xác định; nhưng sai số cực nhỏ trong trạng thái ban đầu có thể tăng theo thời gian.

Một mô tả sai số tăng trưởng theo Lyapunov:

$$
|\delta \mathbf{x}(t)|
\approx
|\delta \mathbf{x}(0)|e^{\lambda t}
$$

Trong đó:

- $\delta \mathbf{x}(0)$: sai số ban đầu.
- $\delta \mathbf{x}(t)$: sai số sau thời gian $t$.
- $\lambda$: số mũ Lyapunov trung bình.
- Nếu $\lambda>0$, sai số tăng theo hàm mũ.

Ý nghĩa:

- Dự báo thời tiết có giới hạn tiên đoán nội tại.
- Tăng độ phân giải, tăng quan trắc và cải thiện vật lý giúp dự báo tốt hơn, nhưng không loại bỏ hoàn toàn hỗn loạn.
- Dự báo ensemble được dùng để mô tả xác suất thay vì chỉ một kịch bản duy nhất.

### 5.3 Vấn đề độ phân giải

Mô hình chia khí quyển thành các ô lưới. Nếu kích thước lưới là $\Delta x,\Delta y,\Delta z$, các quá trình nhỏ hơn lưới không được giải trực tiếp.

Điều kiện Courant-Friedrichs-Lewy cho ổn định số:

$$
C = \frac{U\Delta t}{\Delta x} \le C_{\max}
$$

Trong đó:

- $C$: số Courant.
- $U$: vận tốc đặc trưng.
- $\Delta t$: bước thời gian.
- $\Delta x$: kích thước lưới ngang.
- $C_{\max}$: ngưỡng ổn định phụ thuộc sơ đồ số.

Hệ quả:

- Lưới càng mịn thì $\Delta t$ thường phải càng nhỏ.
- Chi phí tính toán tăng rất nhanh khi tăng độ phân giải không gian.
- Đối lưu, mây, nhiễu loạn lớp biên và địa hình vẫn cần tham số hóa hoặc mô hình lai ở nhiều độ phân giải.

### 5.4 Sai số mô hình và tham số hóa

Các quá trình dưới lưới thường được viết dạng hạng nguồn:

$$
\frac{D\mathbf{x}}{Dt}
= \mathcal{D}(\mathbf{x}) + \mathcal{P}(\mathbf{x},\boldsymbol{\alpha})
$$

Trong đó:

- $\mathcal{D}$: động lực học được giải rõ trên lưới.
- $\mathcal{P}$: tham số hóa vật lý.
- $\boldsymbol{\alpha}$: tập tham số thực nghiệm hoặc bán thực nghiệm.

Thách thức:

- Cùng một tham số hóa có thể hoạt động tốt ở vùng khí hậu này nhưng kém ở vùng khác.
- Đối lưu sâu, mây tầng thấp, mưa cực đoan và tương tác aerosol-mây vẫn là nguồn bất định lớn.
- Sai số vật lý có thể tương tác với sai số động lực học và sai số đồng hóa dữ liệu.

### 5.5 Sai số quan trắc và sai số đại diện

Không quan trắc nào đo đúng hoàn toàn biến mô hình. Có ba loại sai số quan trọng:

- **Sai số thiết bị**: cảm biến bị nhiễu, lệch chuẩn hoặc bị ảnh hưởng bởi môi trường.
- **Sai số toán tử quan trắc**: $\mathcal{H}$ không mô phỏng hoàn hảo phép đo.
- **Sai số đại diện**: quan trắc tại một điểm hoặc một thể tích nhỏ không đại diện hoàn toàn cho trung bình ô lưới mô hình.

Trong đồng hóa dữ liệu, các sai số này thường được gom vào:

$$
\mathbf{R}
= \mathbb{E}
\left[
\boldsymbol{\epsilon}_o
\boldsymbol{\epsilon}_o^T
\right]
$$

Trong đó:

- $\mathbf{R}$: ma trận hiệp phương sai sai số quan trắc.
- $\boldsymbol{\epsilon}_o$: vector sai số quan trắc tổng hợp.
- $\mathbb{E}$: toán tử kỳ vọng.

---

## 6. Cách vận hành tổng thể của một mô hình NWP hiện đại

Một chu kỳ dự báo điển hình gồm:

1. **Thu thập quan trắc**: vệ tinh, radar, trạm bề mặt, radiosonde, aircraft, GNSS, phao biển.
2. **Kiểm soát chất lượng**: loại bỏ hoặc hiệu chỉnh quan trắc lỗi, lệch hoặc không nhất quán.
3. **Đồng hóa dữ liệu**: tạo phân tích ban đầu $\mathbf{x}_a$ bằng 4D-Var, EnKF hoặc hệ lai ensemble-variational.
4. **Tích phân mô hình**: giải phương trình động lực học và tham số hóa vật lý theo từng bước thời gian.
5. **Hậu xử lý**: hiệu chỉnh thống kê, downscaling, tính chỉ số thời tiết, xác suất mưa, cảnh báo cực đoan.
6. **Dự báo ensemble**: chạy nhiều kịch bản để ước lượng bất định và rủi ro.

Dạng khái quát:

$$
\mathbf{x}_{t+\Delta t}
= \mathcal{M}_{t\rightarrow t+\Delta t}(\mathbf{x}_t)
$$

Trong đó:

- $\mathbf{x}_t$: trạng thái khí quyển hiện tại.
- $\mathcal{M}$: mô hình số, bao gồm động lực học, vật lý và sơ đồ số.
- $\mathbf{x}_{t+\Delta t}$: trạng thái dự báo sau một bước thời gian.

---

## 7. Kết luận

Dự báo thời tiết hiện đại dựa trên một hệ thống toán-lý đa tầng. Ở tầng lõi, Primitive Equations mô tả bảo toàn động lượng, khối lượng, nhiệt và ẩm trong khí quyển quay. Ở tầng vật lý, các phương trình vi mô và thực nghiệm mô tả mây, mưa, bức xạ, trao đổi nhiệt và các chỉ số tác động lên con người. Ở tầng thông tin, đồng hóa dữ liệu dùng xác suất, tối ưu hóa và thống kê Bayes để kết hợp mô hình với quan trắc.

Giới hạn lớn nhất của NWP không chỉ nằm ở sức mạnh máy tính, mà còn ở tính hỗn loạn của khí quyển, sai số quan trắc, sai số tham số hóa và khoảng cách giữa quy mô lưới với các quá trình vật lý thật. Vì vậy dự báo hiện đại ngày càng dịch chuyển từ một nghiệm tất định sang dự báo xác suất, nơi bất định được lượng hóa và truyền đạt như một phần cốt lõi của thông tin thời tiết.
