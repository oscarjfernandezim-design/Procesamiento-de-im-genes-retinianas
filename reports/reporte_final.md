# Reporte final de análisis de imágenes

## Metodología resumida
El flujo procesa imágenes desde `data`, las normaliza a `512x512`, extrae el canal verde, aplica análisis en frecuencia, morfología matemática y detección de bordes.
El objetivo es resaltar estructuras retinianas relevantes y generar evidencia visual y cuantitativa para interpretar posibles lesiones.

## Resumen general

- Imágenes analizadas: **22**
- Imágenes con análisis frecuencial: **22**
- Imágenes con análisis morfológico: **22**
- Imágenes con detección de bordes: **22**
- Reducción de complejidad: **resize a 512x512** antes de análisis
- Distribución por carpeta:
  - `train_images`: **22**

## Clasificación morfológica

- posibles microaneurismas o hemorragias: **16**
- hallazgos mixtos: **3**
- posibles exudados: **3**

## Preprocesamiento

| Ruta | Imagen | Media | Varianza | Asimetría | Curtosis |
| --- | --- | --- | --- | --- | --- |
| train_images/00a8624548a9.png | 00a8624548a9.png | 59.9875 | 1296.3758 | -0.7665 | -0.5937 |
| train_images/0a09aa7356c0.png | 0a09aa7356c0.png | 49.4879 | 483.2329 | -0.1881 | 0.7662 |
| train_images/0a1076183736.png | 0a1076183736.png | 38.2926 | 606.3502 | -0.3155 | -0.8994 |
| train_images/0a3202889f4d.png | 0a3202889f4d.png | 45.8806 | 487.9392 | -0.9591 | 0.4398 |
| train_images/0a38b552372d.png | 0a38b552372d.png | 74.3421 | 1617.2712 | -0.9154 | 0.1978 |
| train_images/0a4e1a29ffff.png | 0a4e1a29ffff.png | 65.4508 | 1329.1507 | -0.6281 | 0.3862 |
| train_images/0a61bddab956.png | 0a61bddab956.png | 76.0125 | 1296.3876 | -1.1354 | 0.8397 |
| train_images/0a74c92e287c.png | 0a74c92e287c.png | 19.5307 | 515.8944 | 0.7435 | -0.1169 |
| train_images/0a85a1e8f9e9.png | 0a85a1e8f9e9.png | 73.7744 | 1038.9263 | 0.0628 | 1.6656 |
| train_images/0a902c80d5da.png | 0a902c80d5da.png | 60.3746 | 1045.3534 | -0.9961 | -0.1169 |
| train_images/0a9ec1e99ce4.png | 0a9ec1e99ce4.png | 54.4029 | 716.8520 | 1.0275 | 6.6432 |
| train_images/0abf0c485f66.png | 0abf0c485f66.png | 37.9680 | 1881.0924 | 0.7815 | 0.5117 |
| train_images/0ac436400db4.png | 0ac436400db4.png | 35.5290 | 644.8611 | 0.2258 | 0.6281 |
| train_images/0ad7f631dedb.png | 0ad7f631dedb.png | 64.2502 | 955.3722 | -1.0046 | 0.7555 |
| train_images/0ada12c0e78f.png | 0ada12c0e78f.png | 60.0240 | 1588.1797 | 1.7607 | 4.8188 |
| train_images/0ae2dd2e09ea.png | 0ae2dd2e09ea.png | 66.9798 | 1266.4575 | -1.0438 | -0.0758 |
| train_images/0af296d2f04a.png | 0af296d2f04a.png | 72.3608 | 1909.4876 | -0.7791 | -0.7547 |
| train_images/0afbeeef0ff7.png | 0afbeeef0ff7.png | 54.8749 | 890.3754 | -0.9383 | -0.1342 |
| train_images/0afdfe5f422c.png | 0afdfe5f422c.png | 69.7605 | 1722.4471 | -0.8830 | -0.7410 |
| train_images/0b00f8a77510.png | 0b00f8a77510.png | 23.5471 | 321.4683 | 2.6669 | 18.5012 |
| train_images/0b2ea8f268cf.png | 0b2ea8f268cf.png | 33.4965 | 504.1254 | 0.8143 | 4.3317 |
| train_images/0b3efe669365.png | 0b3efe669365.png | 18.8074 | 572.0957 | 1.4373 | 3.3712 |

## Análisis en frecuencia

| Ruta | Imagen | Energía total | Baja freq. | Alta freq. | Magnitud media |
| --- | --- | --- | --- | --- | --- |
| train_images/00a8624548a9.png | train_images\00a8624548a9.png | 450134120071168.1875 | 0.9950 | 0.0050 | 127.1886 |
| train_images/0a09aa7356c0.png | train_images\0a09aa7356c0.png | 355968945487872.0625 | 0.9971 | 0.0029 | 124.2282 |
| train_images/0a1076183736.png | train_images\0a1076183736.png | 239773183639551.9062 | 0.9937 | 0.0063 | 125.6993 |
| train_images/0a3202889f4d.png | train_images\0a3202889f4d.png | 277381664735232.0312 | 0.9941 | 0.0059 | 127.0276 |
| train_images/0a38b552372d.png | train_images\0a38b552372d.png | 664178143789056.0000 | 0.9953 | 0.0047 | 128.6372 |
| train_images/0a4e1a29ffff.png | train_images\0a4e1a29ffff.png | 542429525835776.0625 | 0.9961 | 0.0039 | 126.9143 |
| train_images/0a61bddab956.png | train_images\0a61bddab956.png | 616397953826816.2500 | 0.9953 | 0.0047 | 129.4881 |
| train_images/0a74c92e287c.png | train_images\0a74c92e287c.png | 147628693389312.0312 | 0.9908 | 0.0092 | 121.8706 |
| train_images/0a85a1e8f9e9.png | train_images\0a85a1e8f9e9.png | 675818825580544.0000 | 0.9944 | 0.0056 | 128.9278 |
| train_images/0a902c80d5da.png | train_images\0a902c80d5da.png | 502099009601536.1875 | 0.9959 | 0.0041 | 127.3641 |
| train_images/0a9ec1e99ce4.png | train_images\0a9ec1e99ce4.png | 381218645868543.9375 | 0.9958 | 0.0042 | 125.8058 |
| train_images/0abf0c485f66.png | train_images\0abf0c485f66.png | 306168888819712.0000 | 0.9965 | 0.0035 | 119.5984 |
| train_images/0ac436400db4.png | train_images\0ac436400db4.png | 264957932601344.0312 | 0.9934 | 0.0066 | 123.9912 |
| train_images/0ad7f631dedb.png | train_images\0ad7f631dedb.png | 495136693813248.0625 | 0.9945 | 0.0055 | 129.4370 |
| train_images/0ada12c0e78f.png | train_images\0ada12c0e78f.png | 479983571042304.2500 | 0.9951 | 0.0049 | 126.7119 |
| train_images/0ae2dd2e09ea.png | train_images\0ae2dd2e09ea.png | 525275557789695.9375 | 0.9971 | 0.0029 | 126.4973 |
| train_images/0af296d2f04a.png | train_images\0af296d2f04a.png | 645648312172543.8750 | 0.9941 | 0.0059 | 128.8169 |
| train_images/0afbeeef0ff7.png | train_images\0afbeeef0ff7.png | 478022133088256.0000 | 0.9939 | 0.0061 | 127.7081 |
| train_images/0afdfe5f422c.png | train_images\0afdfe5f422c.png | 611708674506752.1250 | 0.9949 | 0.0051 | 126.8741 |
| train_images/0b00f8a77510.png | train_images\0b00f8a77510.png | 152219364098048.0312 | 0.9906 | 0.0094 | 123.3113 |
| train_images/0b2ea8f268cf.png | train_images\0b2ea8f268cf.png | 247764215660543.9688 | 0.9903 | 0.0097 | 124.3602 |
| train_images/0b3efe669365.png | train_images\0b3efe669365.png | 150229387313151.9688 | 0.9950 | 0.0050 | 119.2838 |

## Morfología matemática

| Ruta | Imagen | Candidatos claros | Candidatos oscuros | Área clara | Área oscura | Área máx. clara | Área máx. oscura | Densidad clara | Densidad oscura | Confianza | Clasificación |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| train_images/00a8624548a9.png | 00a8624548a9.png | 2 | 36 | 63 | 1587 | 34 | 268 | 0.0002 | 0.0061 | 0.9236 | posibles microaneurismas o hemorragias |
| train_images/0a09aa7356c0.png | 0a09aa7356c0.png | 15 | 14 | 841 | 641 | 150 | 188 | 0.0032 | 0.0024 | 0.1350 | hallazgos mixtos |
| train_images/0a1076183736.png | 0a1076183736.png | 5 | 25 | 232 | 780 | 73 | 240 | 0.0009 | 0.0030 | 0.5415 | posibles microaneurismas o hemorragias |
| train_images/0a3202889f4d.png | 0a3202889f4d.png | 7 | 19 | 211 | 632 | 53 | 208 | 0.0008 | 0.0024 | 0.4994 | posibles microaneurismas o hemorragias |
| train_images/0a38b552372d.png | 0a38b552372d.png | 1 | 23 | 125 | 600 | 125 | 105 | 0.0005 | 0.0023 | 0.6552 | posibles microaneurismas o hemorragias |
| train_images/0a4e1a29ffff.png | 0a4e1a29ffff.png | 3 | 18 | 122 | 748 | 65 | 249 | 0.0005 | 0.0029 | 0.7195 | posibles microaneurismas o hemorragias |
| train_images/0a61bddab956.png | 0a61bddab956.png | 6 | 21 | 251 | 834 | 84 | 146 | 0.0010 | 0.0032 | 0.5373 | posibles microaneurismas o hemorragias |
| train_images/0a74c92e287c.png | 0a74c92e287c.png | 5 | 24 | 326 | 820 | 136 | 157 | 0.0012 | 0.0031 | 0.4311 | posibles microaneurismas o hemorragias |
| train_images/0a85a1e8f9e9.png | 0a85a1e8f9e9.png | 7 | 21 | 725 | 869 | 271 | 186 | 0.0028 | 0.0033 | 0.0903 | hallazgos mixtos |
| train_images/0a902c80d5da.png | 0a902c80d5da.png | 4 | 23 | 214 | 1238 | 138 | 217 | 0.0008 | 0.0047 | 0.7052 | posibles microaneurismas o hemorragias |
| train_images/0a9ec1e99ce4.png | 0a9ec1e99ce4.png | 12 | 6 | 770 | 388 | 190 | 213 | 0.0029 | 0.0015 | 0.3299 | posibles exudados |
| train_images/0abf0c485f66.png | 0abf0c485f66.png | 2 | 21 | 66 | 916 | 35 | 210 | 0.0003 | 0.0035 | 0.8656 | posibles microaneurismas o hemorragias |
| train_images/0ac436400db4.png | 0ac436400db4.png | 3 | 7 | 256 | 108 | 162 | 29 | 0.0010 | 0.0004 | 0.4066 | posibles exudados |
| train_images/0ad7f631dedb.png | 0ad7f631dedb.png | 4 | 17 | 205 | 665 | 107 | 222 | 0.0008 | 0.0025 | 0.5287 | posibles microaneurismas o hemorragias |
| train_images/0ada12c0e78f.png | 0ada12c0e78f.png | 6 | 25 | 275 | 500 | 116 | 107 | 0.0010 | 0.0019 | 0.2903 | posibles microaneurismas o hemorragias |
| train_images/0ae2dd2e09ea.png | 0ae2dd2e09ea.png | 6 | 12 | 333 | 265 | 95 | 97 | 0.0013 | 0.0010 | 0.1137 | hallazgos mixtos |
| train_images/0af296d2f04a.png | 0af296d2f04a.png | 9 | 15 | 807 | 472 | 534 | 174 | 0.0031 | 0.0018 | 0.2619 | posibles exudados |
| train_images/0afbeeef0ff7.png | 0afbeeef0ff7.png | 4 | 18 | 240 | 589 | 105 | 186 | 0.0009 | 0.0022 | 0.4210 | posibles microaneurismas o hemorragias |
| train_images/0afdfe5f422c.png | 0afdfe5f422c.png | 5 | 15 | 189 | 527 | 59 | 134 | 0.0007 | 0.0020 | 0.4721 | posibles microaneurismas o hemorragias |
| train_images/0b00f8a77510.png | 0b00f8a77510.png | 4 | 23 | 388 | 1360 | 163 | 176 | 0.0015 | 0.0052 | 0.5561 | posibles microaneurismas o hemorragias |
| train_images/0b2ea8f268cf.png | 0b2ea8f268cf.png | 2 | 13 | 112 | 1052 | 85 | 290 | 0.0004 | 0.0040 | 0.8076 | posibles microaneurismas o hemorragias |
| train_images/0b3efe669365.png | 0b3efe669365.png | 2 | 30 | 45 | 857 | 25 | 164 | 0.0002 | 0.0033 | 0.9002 | posibles microaneurismas o hemorragias |

## Detección de bordes

| Ruta | Imagen | Sobel | Prewitt | Roberts | Canny |
| --- | --- | --- | --- | --- | --- |
| train_images/00a8624548a9.png | 00a8624548a9.png | 0.0871 | 0.0894 | 0.0664 | 0.0174 |
| train_images/0a09aa7356c0.png | 0a09aa7356c0.png | 0.1434 | 0.1419 | 0.1455 | 0.0101 |
| train_images/0a1076183736.png | 0a1076183736.png | 0.0721 | 0.0759 | 0.0524 | 0.0080 |
| train_images/0a3202889f4d.png | 0a3202889f4d.png | 0.0338 | 0.0335 | 0.0263 | 0.0050 |
| train_images/0a38b552372d.png | 0a38b552372d.png | 0.1123 | 0.1151 | 0.0841 | 0.0270 |
| train_images/0a4e1a29ffff.png | 0a4e1a29ffff.png | 0.1865 | 0.1889 | 0.1781 | 0.0218 |
| train_images/0a61bddab956.png | 0a61bddab956.png | 0.0892 | 0.0884 | 0.0631 | 0.0156 |
| train_images/0a74c92e287c.png | 0a74c92e287c.png | 0.1503 | 0.1513 | 0.1463 | 0.0216 |
| train_images/0a85a1e8f9e9.png | 0a85a1e8f9e9.png | 0.2435 | 0.2435 | 0.2178 | 0.0373 |
| train_images/0a902c80d5da.png | 0a902c80d5da.png | 0.1197 | 0.1193 | 0.0871 | 0.0155 |
| train_images/0a9ec1e99ce4.png | 0a9ec1e99ce4.png | 0.1632 | 0.1668 | 0.1694 | 0.0137 |
| train_images/0abf0c485f66.png | 0abf0c485f66.png | 0.1265 | 0.1269 | 0.1146 | 0.0111 |
| train_images/0ac436400db4.png | 0ac436400db4.png | 0.1050 | 0.1051 | 0.1013 | 0.0137 |
| train_images/0ad7f631dedb.png | 0ad7f631dedb.png | 0.0567 | 0.0563 | 0.0412 | 0.0161 |
| train_images/0ada12c0e78f.png | 0ada12c0e78f.png | 0.0401 | 0.0395 | 0.0430 | 0.0036 |
| train_images/0ae2dd2e09ea.png | 0ae2dd2e09ea.png | 0.0775 | 0.0815 | 0.0586 | 0.0088 |
| train_images/0af296d2f04a.png | 0af296d2f04a.png | 0.1857 | 0.1924 | 0.1529 | 0.0344 |
| train_images/0afbeeef0ff7.png | 0afbeeef0ff7.png | 0.2160 | 0.2144 | 0.1860 | 0.0303 |
| train_images/0afdfe5f422c.png | 0afdfe5f422c.png | 0.1691 | 0.1677 | 0.1606 | 0.0223 |
| train_images/0b00f8a77510.png | 0b00f8a77510.png | 0.1012 | 0.1014 | 0.0958 | 0.0147 |
| train_images/0b2ea8f268cf.png | 0b2ea8f268cf.png | 0.1099 | 0.1110 | 0.1058 | 0.0210 |
| train_images/0b3efe669365.png | 0b3efe669365.png | 0.2188 | 0.2135 | 0.2549 | 0.0092 |

## Interpretación
Las etapas espaciales y morfológicas permiten distinguir cambios locales de intensidad, separar estructuras pequeñas según su brillo y forma, y comparar la densidad de bordes entre imágenes. Esto es suficiente para una práctica de procesamiento de imágenes centrada en detección y análisis, sin introducir un modelo predictivo.