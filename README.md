# Simulasi Potensial & Medan Listrik 2D (Matfis Kasus 1)

Skrip Python (`Matfis kasus 1.py`) untuk memvisualisasikan distribusi **potensial listrik ($V$)** dan **garis medan listrik ($\mathbf{E}$)** 2D di sekitar kawat bermuatan garis yang berada di atas pelat konduktor grounded menggunakan **metode bayangan (method of images)**.

## Model Fisika
Dengan kawat bermuatan seragam $+\lambda$ di $(0, d)$ dan muatan bayangan $-\lambda$ di $(0, -d)$ terhadap pelat konduktor di $y = 0$:

- Kuadrat jarak:
  $$r_1^2 = x^2 + (y - d)^2, \qquad r_2^2 = x^2 + (y + d)^2$$
- Potensial listrik:
  $$V(x, y) = \frac{\lambda}{4\pi\varepsilon_0} \ln\!\left(\frac{r_2^2}{r_1^2}\right)$$
- Komponen medan listrik:
  $$E_x = \frac{\lambda}{2\pi\varepsilon_0}\left(\frac{x}{r_1^2} - \frac{x}{r_2^2}\right), \qquad E_y = \frac{\lambda}{2\pi\varepsilon_0}\left(\frac{y - d}{r_1^2} - \frac{y + d}{r_2^2}\right)$$

Singularitas di sekitar kawat ($r_1^2 < 0.0025$) di-masking sebelum plotting.

## Fitur Utama
- Grid 2D beresolusi `400 x 400` pada rentang `x ∈ [-2.5, 2.5]` dan `y ∈ [0.01, 3.0]`.
- Garis ekipotensial (`plt.contour`) dengan label nilai potensial (`1` hingga `40` V).
- Garis medan listrik (`plt.streamplot`) yang dimulai melingkari posisi kawat.
- Penanda visual pelat konduktor (`V = 0` di `y = 0`) dan kawat bermuatan di `(0, d)`.

## Struktur Proyek
```text
.
├── Matfis kasus 1.py
└── README.md
