# Guion del video v10 (aprobado)

Voz en español con subtítulos completos en inglés. Duración de la maqueta: 2:59. Las líneas 1 a 3 no se cambian. La maqueta animada no está en el repo; las tomas reales del NAS reemplazan las escenas marcadas con "EN EL VIDEO FINAL".

## Narración, palabra por palabra

1. *(voz del extorsionador)* "Págame la cuota del día, o te matamos cuando estés conduciendo."
2. "En Lima, una línea de buses es una empresa: el dueño de la empresa, los choferes que manejan los buses, y los cobradores que van dentro cobrando el pasaje. Todos recorren la misma ruta, todos los días."
3. "A todos les cobran por dejarlos trabajar. Si no pagan, los amenazan de muerte a ellos o a sus familias."
4. "Y las amenazas son reales: en menos de dos años, ciento cincuenta y dos personas murieron en ataques al transporte."
5. "Hay más de ochenta y cinco mil denuncias, y solo veinte sentencias."
6. "Por eso creamos Extortion Case Hub, hecho solo para líneas de buses: un Skill dentro del NAS que convierte las evidencias de extorsión de los trabajadores en informes detallados: cada amenaza y cada pago, en orden de fecha, con su prueba al lado."
7. "Su objetivo: que cada trabajador entienda su situación, y decida qué hacer con esa información: denunciar, o guardarla para sí."
8. "Lo probamos con una línea inventada: un dueño, cuatro choferes y un cobrador."
9. "Entre todos guardan cuarenta y ocho archivos de siete tipos. Cada uno los sube a su propia carpeta en el NAS de la línea, junto con la ruta."
10. "Hoy, cada trabajador guarda sus pruebas por separado, y nadie une los casos."
11. "Para unirlos, basta una frase: le pedimos a Extortion Case Hub el informe de toda la línea."
12. "Por dentro, el Skill es un conjunto de instrucciones que reparte el trabajo entre los agentes del NAS: audios, imágenes, documentos, y la huella digital de cada archivo."
13. "Para unir casos sigue reglas: una misma cuenta o un archivo idéntico pesa más que un alias, y un teléfono solo nunca basta."
14. "Así entrelaza los casos, y aparece lo que nadie veía por separado: en esta línea de prueba, tres víctimas distintas pagaban a la misma cuenta."
15. "Además, el mismo video llegó a dos choferes, y cuatro incidentes ocurrieron en el mismo tramo de la ruta."
16. "No eran casos sueltos: compartían cuentas, archivos y lugares. Y cada dato va con su archivo de origen."
17. "Si algo no se lee o no se oye, no inventa: lo marca, y dice qué falta."
18. "El informe completo es solo para el dueño o administrador de la línea."
19. "Cada trabajador abre solo su carpeta del NAS, y recibe su propio informe: cuántos casos comparten su cuenta o su número, pero nunca quiénes."
20. "No tiene valor legal: la decisión es del trabajador. Si denuncia, lleva sus pruebas en orden."
21. "Para guardar, el NAS pide aprobación."
22. "Y después verifica, con la huella digital, que nada guardado fue alterado."
23. "Lo comparamos con las respuestas que pusimos en el caso de prueba: encontró todas las coincidencias, y ninguna falsa."
24. "Extortion Case Hub: lo que cada trabajador guardaba por separado, ahora es un caso que entiende, con pruebas verificables."

La narración asume que todo funciona en el NAS. Lo que falle en la prueba se corrige en el guion antes del video final: no se narra nada que no se vea.

## Tomas reales del NAS que hacen falta

| Línea | Toma |
|---|---|
| 9 | El administrador de archivos con `Extorsion/Caso-Linea47` y las carpetas de cada trabajador |
| 11 | El pedido T1 escrito a Uliya |
| 12 | Los agentes del NAS trabajando (lo que muestre Uliya mientras corre) |
| 14–16 | El informe real: la cuenta compartida, el video idéntico, el tramo Mercado – Puente, y cada dato con su archivo de origen |
| 17 | La sección de vacíos del informe (nota inaudible, captura sin fecha, comprobante ilegible, "la curva") |
| 18–19 | El informe personal de B con las coincidencias de la línea y sin nombres de otros (prueba T10), idealmente como el usuario `chofer_b` |
| 21 | El aviso de aprobación del propio NAS (prueba T2) |
| 22 | La verificación de integridad: limpia y después con una copia alterada (prueba T9) |
| 23 | Los números reales: coincidencias fuertes y medias encontradas, falsas, % de archivos con SHA-256 y el tiempo de T1 |

Encima de las tomas van en pantalla: los 4 agentes con su tarea, la tabla de reglas (fuerte, media, débil), el letrero "Resultados de este caso de prueba", el código L-01 y la comparación de huellas.

No mostrar marcas de terceros: no hacer zoom a nombres de archivo con la marca de la app de chat.
