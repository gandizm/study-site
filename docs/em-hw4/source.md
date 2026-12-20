# 第四次作业｜平面波的反射与折射
记号：采用课件的 $e^{j\omega t}$ 约定；相量给峰值，非有效值。电场反射系数在课件中记为 $R$，教材通常记为 $\Gamma$。空气波阻抗 $\eta_0\approx377\,\Omega$，光速 $c\approx3.00\times10^8\,\mathrm{m/s}$。角度均从界面法线量。教材为钟顺时《电磁场与波》（第2版），习题见纸书194–196页，末题配图见197页。
## 6.1-1｜行波与驻波的能量峰值
@ 194 | 4,6,9,13 | 正入射于理想导体；入射电场振幅为 0.1 V/m。求入射波两种能量密度的峰值、空气中合成场强峰值，以及合成场的两种能量密度峰值。
### 写在作业上
(a) 行波中 $H_{i0}=E_{i0}/\eta_0$，故
$$w_{ei,\max}=\frac{\varepsilon_0 E_{i0}^2}{2}=w_{mi,\max}=4.43\times10^{-14}\ \mathrm{J/m^3}.$$
(b) 理想导体使电场全反射。合成电、磁场的振幅最大值分别为
$$E_{\max}=2E_{i0}=0.200\ \mathrm{V/m},\qquad H_{\max}=\frac{2E_{i0}}{\eta_0}=5.31\times10^{-4}\ \mathrm{A/m}.$$
(c) 分别代入瞬时能量密度，有
$$w_{e,\max}=\tfrac12\varepsilon_0 E_{\max}^2=w_{m,\max}=\tfrac12\mu_0 H_{\max}^2=1.77\times10^{-13}\ \mathrm{J/m^3}.$$
### 为什么这样算
题目先问“入射波”，后两问改问“空气中”，后者要把反射波也加上。导体表面切向电场相消，切向磁场相加；离表面四分之一波长处正好相反。因此两种场各自都能达到单个行波振幅的两倍，但波腹不在同一处，不能把两个峰值当作同一点的总能量。题中问最大值，用 $\varepsilon E_0^2/2$；一个周期的电能密度平均值才是 $\varepsilon E_0^2/4$。
## 6.1-2｜用驻波图反求介电常数与频率
@ 194 | 18,20,21 | 空气中的波正入射于非磁性介质墙；图中波峰 1.5 V/m、波谷 0.5 V/m，界面 z=0 是波谷，相邻波峰在 −3 m 与 −1 m。求墙的相对介电常数和频率。
### 写在作业上
(a) 驻波比 $S=1.5/0.5=3$，故 $|R|=(S-1)/(S+1)=1/2$。界面为电场波谷，$R=-1/2$。由
$$\frac{\eta_2}{\eta_0}=\frac{1+R}{1-R}=\frac13,\qquad \mu_r=1,\quad\frac{\eta_2}{\eta_0}=\frac1{\sqrt{\varepsilon_r}},$$
得 $\varepsilon_r=9$。
(b) 相邻波峰间距为 $\lambda_0/2=2\,\mathrm m$，故 $\lambda_0=4\,\mathrm m$，$f=c/\lambda_0=75\,\mathrm{MHz}$。
### 为什么这样算
先看纵轴：峰谷之比只告诉你反射有多强，不告诉你符号。再看界面位置：那里振幅最小，说明反射电场与入射电场反向，所以取负。最后看横轴：沿驻波从峰到下一个峰只走了半个波长。也可以先算两个行波的振幅分别为 $(1.5+0.5)/2=1.0$ 和 $(1.5-0.5)/2=0.5$ V/m 作为复核。
## 6.1-4｜由透射功率反求介电常数
@ 195 | 16,20,22,25 | 波从空气正入射于无损、非磁介质，96% 的入射功率进入介质。求相对介电常数。
### 写在作业上
无损界面有 $|R|^2=1-0.96=0.04$。正入射时
$$R=\frac{\eta_2-\eta_0}{\eta_2+\eta_0}=\frac{1-\sqrt{\varepsilon_r}}{1+\sqrt{\varepsilon_r}}.$$
按通常的介质 $\varepsilon_r>1$，取 $R=-0.2$，得 $\sqrt{\varepsilon_r}=1.5$，即 $\boxed{\varepsilon_r=2.25}$。
### 为什么这样算
96% 是功率比，不是电场比。先扣掉透射，剩下的 4% 才是反射功率；开平方得电场反射系数的绝对值 0.2。与上一题不同，这一题没有给驻波图或反射电场相位，无法从测量本身找回符号。教材第168页和课件第16页讨论普通介质时取介质2的介电常数较大，因此主答取负号。如果仅按题面给出的无损、非磁条件而不取此假设，$R=+0.2$ 对应的另一支 $\varepsilon_r=4/9$ 也符合功率测量。
## 6.2-1｜由接收点的场求波向和另一点的相量
@ 195 | 27,29,30,31 | 原点所给电场沿 x＋2z，磁场沿＋y。求传播方向、磁场振幅、平均功率流密度及 P(λ,λ,−λ) 处的两场。题面把电场幅度 E₀ 的单位印成了 mA/m。
### 写在作业上
(a) 取振幅同相，按 $\overline E\times\overline H^{\,*}$ 的方向，
$$\hat s=\frac{(\hat x+2\hat z)\times\hat y}{\sqrt5}=\frac{-2\hat x+\hat z}{\sqrt5}.$$
(b) $H_0=|\overline E(0)|/\eta_0=\sqrt5 E_0/\eta_0$。
(c) $\overline S_{\mathrm{av}}=\hat s\,5|E_0|^2/(2\eta_0)$。
(d) $\hat s\cdot\overline r_P=-3\lambda/\sqrt5$。令 $q_P=e^{-j(2\pi/\lambda)\hat s\cdot\overline r_P}=e^{j6\pi/\sqrt5}$，则
$$\overline E(P)=(\hat x+2\hat z)E_0q_P,\qquad \overline H(P)=\hat y\,\frac{\sqrt5 E_0}{\eta_0}q_P.$$
题面单位与 $E_0$ 的量纲不符。若按 $E_0=1\,\mathrm{mV/m}$ 理解，$H_0=5.93\,\mathrm{\mu A/m}$，$|\overline S_{\mathrm{av}}|=6.63\,\mathrm{nW/m^2}$；不作此订正时，以上符号结果仍成立。
### 为什么这样算
振幅 $E_0$ 是 x 分量，不是整个电场的模；还有一个两倍大小的 z 分量，所以模为 $\sqrt5 E_0$。平面波的相位只由位置在传播方向上的投影决定。P 点虽有三个坐标，传播方向却没有 y 分量，y 不进入相位；两场使用同一个相位因子。所给题面未注明单位订正，不能把推测的数值当作已知条件。
## 6.2-3｜从相位读波矢，求理想导体面电流
@ 195 | 30,31,43,45,48,49 | 空气中向 z=0 理想导体入射，电场复振幅的分量为 −8x＋Cz（μV/m），空间因子为 exp[−jπ(6x＋8z)]。求波向、波长、入射角、C 及导体面电流。
### 写在作业上
(a) $\overline k_i=\pi(6\hat x+8\hat z)$，$k_0=10\pi\,\mathrm{rad/m}$；故 $\hat s_i=(3\hat x+4\hat z)/5$，$\lambda_0=2\pi/k_0=0.20\,\mathrm m$。
(b) $\cos\theta_i=4/5$，$\theta_i=36.87^\circ$。横向性给 $6(-8)+8C=0$，得 $C=6$。
(c) 令 $q_i=e^{-j\pi(6x+8z)}$，则 $\overline H_i=(\hat s_i\times\overline E_i)/\eta_0=-\hat y(10/\eta_0)q_i\,\mathrm{\mu A/m}$。取由导体指向空气的外法向 $\hat n=-\hat z$，表面切向磁场为入射值的两倍，故
$$\overline J_s=\hat n\times\left.2\overline H_i\right|_{z=0}=-\hat x\,\frac{20}{\eta_0}e^{-j6\pi x}\ \mathrm{\mu A/m}\ \approx-\hat x\,53.1e^{-j6\pi x}\ \mathrm{nA/m}.$$
### 为什么这样算
指数告诉你“往哪里走”，前面的向量告诉你“场朝哪里指”。二者必须垂直，先用这个条件求 C，再做叉乘。注意导体在 $z>0$ 一侧，所以它的外法向是 $-\hat z$，不是 $+\hat z$。最后虽令 $z=0$，相位中随 x 变化的一项不能删。
## 6.2-4｜平行极化斜入射：磁场波节、两种速度和表面电流
@ 195 | 39,43,44,45 | 平行极化波斜入射于理想导体；依题指定的式(6.3-19)与(6.3-23)，求磁场波节波腹位置、合成波沿界面的相速与能速、表面电流。介质1位于 z≤0。
### 写在作业上
设 $\theta=\theta_1$，$k_x=k_1\sin\theta$，$k_z=k_1\cos\theta$，$v_1=\omega/k_1$。按教材平行极化的反射基矢，理想导体极限给 $R_\parallel=+1$。入、反磁场相加：
$$\overline H=\hat y\,\frac{E_{i0}}{\eta_1}(e^{-jk_z z}+e^{jk_z z})e^{-jk_xx}=\hat y\,\frac{2E_{i0}}{\eta_1}\cos(k_z z)e^{-jk_xx}.$$
(a) $m=0,1,\ldots$，介质1侧的波节与波腹分别在
$$z_{\mathrm{node}}=-\frac{(2m+1)\lambda_1}{4\cos\theta},\qquad z_{\mathrm{max}}=-\frac{m\lambda_1}{2\cos\theta}.$$
(b) 沿 $+x$ 的相速 $v_p=\omega/k_x=v_1/\sin\theta$，平均能量输运速度 $v_e=v_1\sin\theta$，有 $v_pv_e=v_1^2$。
(c) $\displaystyle\overline J_s=(-\hat z)\times\left.\overline H\right|_{z=0}=\hat x\,\frac{2E_{i0}}{\eta_1}e^{-jk_xx}$。
### 为什么这样算
课本式(6.3-19)给出平行极化的入、反场，式(6.3-23)给反射系数。理想导体要求表面切向电场相消，但切向磁场相加，所以磁场在界面是波腹。相位沿 x 改变的快慢只由 $k_x$ 决定；能流则是两束波沿界面的净输运。对一个横向驻波周期，把平均功率和平均储能分别积分后取比，得到 $v_e=v_1\sin\theta$。相速可以大于 $v_1$，并不表示能量超速。可用教材式(6.2-27c)直接核对合成磁场。
## 6.3-1｜单位界面面积真正透过多少功率
@ 196 | 53,55,60 | 垂直极化波由空气射向相对介电常数4的非磁无损介质；入射角60°，入射电场振幅5 V/m。求每单位界面面积的透射平均功率。
### 写在作业上
$n_1=1,\ n_2=2$。由折射定律 $\sin\theta_2=\sqrt3/4$，故 $\cos\theta_2=\sqrt{13}/4$。垂直极化有
$$R_\perp=\frac{n_1\cos\theta_1-n_2\cos\theta_2}{n_1\cos\theta_1+n_2\cos\theta_2}=\frac{1-\sqrt{13}}{1+\sqrt{13}}\approx-0.56574.$$
无损界面的法向能流守恒，因此
$$\langle S_{t,n}\rangle=\frac{5^2}{2\eta_0}\cos60^\circ(1-|R_\perp|^2)\approx1.127\times10^{-2}\ \mathrm{W/m^2}.$$
### 为什么这样算
“每单位界面面积”不是垂直于光线的面积。把入射平均功率流沿法向投影，再扣掉反射回去的部分。按课件另一条路线，也可先由切向电场连续得 $T_\perp=1+R_\perp=0.43426$，再算 $|5T_\perp|^2\cos\theta_2/(2\eta_2)$，其中 $\eta_2=\eta_0/2$。两种计算应给同一个 11.27 mW/m²。
## 6.3-2｜混合极化的反射：先分量，再合成
@ 196 | 53,56,57,58 | 分界面 z=0，空气射向 εᵣ=2.7 的非磁介质。给定入射电场 (x−z＋j√2 y)E₀ exp[−jπ(x＋z)]（x、y、z 表单位方向）。求入射磁场、反射电磁场及反射极化。
### 写在作业上
令 $q_i=e^{-j\pi(x+z)}$，$q_r=e^{-j\pi(x-z)}$。$\hat s_i=(\hat x+\hat z)/\sqrt2$，$\hat s_r=(\hat x-\hat z)/\sqrt2$。
(a) $\overline H_i=(\hat s_i\times\overline E_i)/\eta_0$，即
$$\overline H_i=\frac{E_0q_i}{\eta_0}\,[\sqrt2\hat y+j(-\hat x+\hat z)].$$
(b) 入射面为 xz 面。$\theta_1=45^\circ$，$\sin\theta_2=\sin45^\circ/\sqrt{2.7}$。按课件平行、垂直极化的基矢，两个反射系数为
$$R_\parallel=\frac{2.7-\sqrt{4.4}}{2.7+\sqrt{4.4}}\approx0.12556,\qquad R_\perp=\frac{1-\sqrt{4.4}}{1+\sqrt{4.4}}\approx-0.35434.$$
反射场为
$$\overline E_r=E_0q_r[-R_\parallel(\hat x+\hat z)+j\sqrt2 R_\perp\hat y],$$
$$\overline H_r=\frac{E_0q_r}{\eta_0}[\sqrt2R_\parallel\hat y+jR_\perp(\hat x+\hat z)].$$
(c) 反射波为**右旋椭圆极化**，长轴沿 y。
### 为什么这样算
这不是一道只套一个反射系数的题。沿 y 的分量垂直于入射面，乘 $R_\perp$；沿 xz 面的分量平行于入射面，乘 $R_\parallel$。反射后波矢的法向分量变号，平行极化单位矢量也换成 $\hat p_r=-(\hat x+\hat z)/\sqrt2$。在满足 $\hat p_r\times\hat y=\hat s_r$ 的基底中，反射电场的两分量系数正比于 $R_\parallel$ 与 $jR_\perp$：前者为正，后者为负虚数。去掉公共相位，固定一点随时间增加，电场从 $\hat p_r$ 朝 $+\hat y$ 转，按右手约定为右旋；分量幅值不同，所以不是圆极化。
## 6.4-2｜已有入射角与无反射入射角
@ 196 | 56,57,60,63 | 空气射向 z=0 平面上的无损介质，εᵣ=9、μᵣ=1。入射电场方向为 (√3 x−z)/2，幅度 E₀，相因子 exp[−jπ(x＋√3 z)/2]。求方向与角、场及反射功率百分比，再求零反射条件并验证透射功率。
### 写在作业上
(a) 相位给出 $\hat s_i=(\hat x+\sqrt3\hat z)/2$，故 $\theta_1=30^\circ$。$n_2=3$，$\theta_2=\arcsin[(\sin30^\circ)/3]=\arcsin(1/6)\approx9.59^\circ$。
(b) 令 $q_i=e^{-j\pi(x+\sqrt3z)/2}$，$q_r=e^{-j\pi(x-\sqrt3z)/2}$。此为平行极化，故
$$\overline H_i=\hat y\,E_0q_i/\eta_0,\qquad R_\parallel=\frac{9\sqrt3-\sqrt{35}}{9\sqrt3+\sqrt{35}}\approx0.44978,$$
$$\overline E_r=-\frac{\sqrt3\hat x+\hat z}{2}\,R_\parallel E_0q_r,\qquad \gamma=|R_\parallel|^2\approx20.23\%.$$
(c) 使反射功率为零，取布儒斯特角 $\theta_B=\arctan(n_2/n_1)=\arctan3=71.565^\circ$。
(d) 此时 $\theta_{2B}=90^\circ-\theta_B$，$\cos\theta_{2B}/\cos\theta_B=3$，由切向电场连续 $T_\parallel=\cos\theta_B/\cos\theta_{2B}=1/3$。故
$$\tau=\frac{n_2\cos\theta_{2B}}{n_1\cos\theta_B}|T_\parallel|^2=3\times3\times(1/3)^2=1=100\%.$$
### 为什么这样算
前两问是“现在怎样”，入射角已经由题给相位固定为 30°。后两问是“改到什么角度”，必须重新计算折射角，不能沿用 9.59°。在布儒斯特角，电场透射系数不是1，功率却全部透过，因为波阻抗和入射、折射方向都不同。
## 6.4-3｜多大介电常数能约束任意入射角
@ 196–197 | 65,66,71 | 介质棒和外界都是非磁媒质，外界为空气。根据题图6-5，求使任一从端面入射并进入棒内的射线均满足侧壁全反射的 εᵣ 条件。
### 写在作业上
令 $n=\sqrt{\varepsilon_r}$，$\theta_0$ 为端面入射角，$\theta_2$ 为棒内射线与轴的夹角，$\theta_1$ 为侧壁入射角。端面满足
$$\sin\theta_0=n\sin\theta_2,\qquad \theta_1=90^\circ-\theta_2.$$
侧壁全反射要求 $\sin\theta_1\ge 1/n$，故
$$1-\frac{\sin^2\theta_0}{n^2}\ge\frac1{n^2}\quad\Longrightarrow\quad \varepsilon_r\ge 1+\sin^2\theta_0.$$
要对所有能由端面入射的方向成立，取 $\sin^2\theta_0$ 的上界1，得 $\boxed{\varepsilon_r\ge2}$。
### 为什么这样算
端面和侧壁是两面不同的界面，法线互相垂直。同一条棒内射线在端面量得折射角，在侧壁量得互余的入射角。端面入射角越大，侧壁的全反射越难满足；检验最不利的掠入极限即可。取 $\varepsilon_r=2$ 时，实际非掠入射的射线仍严格满足全反射；若希望极限处也留有余量，则取 $\varepsilon_r>2$。
