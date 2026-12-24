# Datos contradictorios por confirmar (auditoría SEO, 2026-12-23)

## 4. Contradicciones de datos (sin corregir: decide el dueño)

"Ficha" = datos rápidos de la página (`QUICK_FACTS`). "Texto" = intro, horario, incluidos y FAQ. Salvo que se indique, pasa igual en ES y EN. `llms.txt` suele coincidir con la ficha.

### Críticas (afectan lo que el cliente paga, recibe o a qué hora llega)

1. **Parapente**: Horario ya corregido: 10:00 AM-4:00 PM. Duración ya corregida: 5-7 min en el aire, 1 h o más en total. Despegue: Supay / Cerro Mirador vs Cerro Maldito / Supay. Video "incluido", pero el texto pide traer MicroSD o celular (solo ES).
2. **Buceo**: 8:30 AM y 3.5 h (texto) vs 9:00 AM y 3 h (ficha, llms). S/ 480 = US$ 145 (texto) vs ≈ US$ 131 (ficha, `/tours`, llms). S/ 850 = US$ 255 usa otro tipo de cambio que el resto del sitio. llms omite Islas Blanca y la entrada de S/ 16. Instructor "uno a uno" (portada, ficha EN) vs máx. 2 por instructor (ficha). "PADI" en ficha, portada y llms; el texto solo dice "instructor certificado".
3. **Tambo Colorado**: entrada incluida (texto, meta) vs S/ 5 aparte (llms). 3.5 h (texto) vs 3 h (ficha, llms).
4. **Yakupark**: 10:00 AM-5:30 PM y desde 5 años (texto) vs 9:00 AM-5:00 PM y desde 7 años (ficha, llms).
5. **Paracas + Huacachina**: la ficha ("Mar, Reserva y Dunas") y llms incluyen la Reserva Nacional; el itinerario y los incluidos no. Salida 7:45 vs 8:00 AM. 10 h (ficha) vs 7:45 AM-6:30 PM (10 h 45).
6. **Ballestas + Reserva**: embarque 7:45 AM (texto) vs salida 8:00 AM con recojo 7:45 (ficha). Fin 3:00 PM (texto) vs 2:30 PM (llms); 6.5 h (ficha) vs unas 7 h 15 del texto.
7. **Cuatrimotos / mini buggies**: S/ 120 "por persona" (etiqueta de precio) vs por vehículo (FAQ; llms: por buggy de 2 personas). llms omite las cuatrimotos y la entrada de S/ 11.
8. **Kayak**: hasta 12:00 PM (texto) vs 9:00 AM (ficha, llms). S/ 60 es alquiler sin guía, con guía a tarifa adicional (texto) vs tour o travesía de 1.5-2 h (ficha, llms). Dice "alquiler por horas" sin decir qué tiempo cubren los S/ 60.
9. **Ruta del Pisco**: 10:30 AM y 4.5 h (texto) vs 10:00 AM y 4 h (ficha, llms). Entradas a bodegas aparte (texto); llms no lo avisa y nombra El Catador / Tacama, mientras el texto dice que las bodegas varían.
10. **Trekking**: edad mínima 10 años y caminata de casi 2.5 h (texto) vs 8 años y unas 2 h (portada).
11. **"Recojo gratuito en hotel"** sale en todos los tours por la plantilla, pero el traslado está excluido en Huacachina (encuentro en Ica), Adrenarena (bajo solicitud) y Yakupark.
12. **"S/ 16 en efectivo para tasas de muelle"** (Qué llevar, categoría mar) sale también en Kayak y Yakupark, cuyos textos no mencionan esa tasa.

### Menores

13. **Reserva Nacional**: guía "en español" (incluidos ES) vs bilingüe (ficha, EN, llms). Playa La Mina: baño solo en tours de temporada (texto) vs "parada clásica para nadar" (guía del circuito). llms agrega Yumaque e Istmo, que el tour no menciona.
14. **Huacachina**: turnos 4:00 y 4:30 PM (texto) vs solo 4:00 PM (ficha, llms).
15. **Adrenarena**: "familiar, todas las edades" (FAQ) vs "Moderado - Alto, extrema" (ficha). llms agrega tirolesa, que la página no ofrece.
16. **Traslados**: solo cotización (página) vs "desde S/ 150 / US$ 40" (llms). La plantilla muestra "Por persona · Sin cargos ocultos" aunque la tarifa es por vehículo.
17. **Pagos**: la portada lista Yape, Plin, transferencia y tarjeta; los tours y llms, tarjeta y efectivo.
18. **Tiempos**: Paracas-Ica 1 h (llms) vs 1 h 20 (web). Lima-Paracas 3.5 h (llms) vs 3.5-4 h (web).
19. **"Grupo reducido"** sale por plantilla en Islas Ballestas, cuya ficha dice "Lancha Compartida".

### Por vencer o sin sustento en el repo

- `priceValidUntil` es 2026-12-31 en los 14 tours con precio: el dueño debe confirmar los precios antes de extenderlo.
- Superlativos sin fuente: "dunas más altas de Sudamérica", "único oasis natural de Sudamérica", "parque inflable más grande de Sudamérica", parapente "100% seguro". No usarlos en titles ni metas.

