# TP Principio DIP – SOLID

## Consigna (resumen)
Sistema de notificaciones. Parte 1: EmailService + NotificacionService acoplado, ejecutar y responder 3 preguntas.
Parte 2: abstracción `Mensajeria.enviar(mensaje)`, Email/WhatsApp/SMS, NotificacionService depende de la
abstracción con inyección por constructor, demostrar intercambio. Parte 3: Push sin modificar NotificacionService.
Parte 4: preguntas conceptuales. Opcional: envío por múltiples canales sin modificar lo existente.
Restricciones: sin if/switch ni instanciar concretas dentro de NotificacionService; demo con >= 4 canales.
Entregables: código, UML, capturas (las saca el alumno), respuestas, README.

## Decisiones
- Fases livianas (no SDD).
- Parte 1 como código aparte (`parte1_sin_dip/`).
- Python + unittest, misma estructura MVC que TP-PatronesDeDiseñoStrategy+Chain (model/domain + services, view, controller).
- Sin capa DAO: la consigna no pide persistencia.
- Los canales no hacen print: devuelven el texto del envío simulado y la vista lo muestra (regla de la vista única).
- UML en Mermaid dentro del README.

## Plan
1. `parte1_sin_dip/`: email_service.py, notificacion_service.py (crea EmailService adentro), main.py.
2. `src/model/domain/mensajeria.py`: ABC Mensajeria.
3. `src/model/services/canales.py`: EmailService, WhatsAppService, SMSService.
4. `src/model/services/notificacion_service.py`: recibe Mensajeria por constructor.
5. `src/model/services/canal_push.py`: PushService (Parte 3, archivo nuevo).
6. `src/model/services/mensajeria_multiple.py`: desafío opcional (Composite).
7. view/consola_view.py, controller/notificacion_controller.py, main.py (composition root).
8. tests/ con unittest.
9. README: estructura, cómo correr, UML, respuestas Parte 1 y 4 (borrador para que el alumno reescriba).
10. Verificar: correr ambos main y los tests.

## Progreso
- [x] Análisis
- [x] Plan aprobado
- [x] Paso 1: parte1_sin_dip/ creado y ejecutado OK (`python -m parte1_sin_dip.main`)
- [x] Paso 2: mensajeria.py, canales.py (destinatario en el constructor de cada canal), notificacion_service.py. Probado con script suelto: los 3 canales funcionan con el mismo NotificacionService.
- [x] Paso 3: canal_push.py (PushService). Verificado con sha1sum que notificacion_service.py, canales.py y mensajeria.py no cambiaron.
- [x] Paso 4: mensajeria_multiple.py (Composite, recibe list[Mensajeria], devuelve resultados unidos por "\n"). Probado con los 4 canales; hashes OK.
- [x] Paso 5: view/consola_view.py, controller/notificacion_controller.py, src/main.py (composition root). `python -m src.main` OK; ningún print fuera de view/.
- [x] Paso 6: tests/ (15 tests, todos OK con `python -m unittest discover -v tests`) + README.md (estructura, cómo correr, UML Mermaid final y Parte 1, respuestas Parte 1 y 4 en borrador, sección de capturas vacía).
- [x] Paso 7: verificación final OK (ambos main, 15 tests, AST de NotificacionService sin if/match ni constructores, sin prints fuera de view, 5 subclases de Mensajeria). El alumno agregó capturas en image/README/ y retocó docstrings.
- [x] Cierre: el alumno decidió dejar las respuestas así; comentario HTML de capturas borrado. TP terminado, sin commit (no lo pidió).
- Nota: `mkdir` desde Bash falla en esta carpeta (OneDrive?); usar Write para crear archivos.
