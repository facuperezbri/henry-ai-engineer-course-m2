# FAQ y Documentación Integral — TechNova Solutions

## 1. Introducción General

TechNova Solutions es una empresa ficticia dedicada al desarrollo de plataformas SaaS para gestión empresarial, con foco en analítica avanzada, automatización de procesos y herramientas colaborativas. Este documento reúne políticas internas, documentación técnica, preguntas frecuentes de clientes y procedimientos operativos del equipo.

El objetivo es centralizar información relevante para empleados, clientes y sistemas automatizados de recuperación de conocimiento (RAG), facilitando respuestas rápidas, consistentes y precisas.

---

## 2. Políticas de Recursos Humanos (RRHH)

### 2.1 Horarios de Trabajo

El horario estándar es de lunes a viernes de 9:00 a 18:00 (hora local). Sin embargo, se permite flexibilidad horaria siempre que el empleado cumpla con 40 horas semanales y esté disponible para reuniones clave.

### 2.2 Modalidad de Trabajo

- Remoto: permitido para todos los roles técnicos.
- Híbrido: opcional para empleados en ciudades con oficinas.
- Presencial: requerido solo para ciertos roles administrativos.

### 2.3 Vacaciones

- 15 días hábiles anuales para empleados con menos de 5 años.
- 20 días hábiles para empleados con más de 5 años.
- Las vacaciones deben solicitarse con al menos 2 semanas de anticipación.

### 2.4 Licencias

- Enfermedad: sin límite estricto, sujeto a certificación médica.
- Paternidad: 10 días corridos.
- Maternidad: 90 días corridos.
- Licencias especiales: evaluadas caso por caso.

### 2.5 Evaluaciones de Desempeño

Se realizan cada 6 meses e incluyen:

- Autoevaluación
- Evaluación del manager
- Feedback 360 (opcional)

---

## 3. Beneficios

### 3.1 Salud

- Cobertura médica premium para empleado y grupo familiar.
- Acceso a programas de bienestar mental.

### 3.2 Educación

- Presupuesto anual de USD 1000 para cursos.
- Acceso a plataformas como Udemy y Coursera.

### 3.3 Equipamiento

- Laptop provista por la empresa.
- Bono único para home office.

### 3.4 Compensación

- Salarios en USD para roles técnicos.
- Bonos por performance anual.

---

## 4. Documentación Técnica del Producto

### 4.1 Descripción del Producto

La plataforma TechNova Core permite:

- Gestión de usuarios y permisos
- Dashboard analítico en tiempo real
- Integraciones vía API REST

### 4.2 Arquitectura

- Backend: Node.js + PostgreSQL
- Frontend: React
- Infraestructura: AWS (EC2, S3, RDS)

### 4.3 Autenticación

Se utiliza JWT (JSON Web Tokens):

- Login retorna access_token
- Expiración: 24 horas
- Refresh token disponible

### 4.4 Endpoints Principales

#### Login

POST /api/auth/login

#### Obtener usuarios

GET /api/users

#### Crear usuario

POST /api/users

### 4.5 Manejo de Errores

- 400: Bad Request
- 401: Unauthorized
- 500: Internal Server Error

---

## 5. FAQ de Clientes

### 5.1 ¿Cómo creo una cuenta?

Podés registrarte desde la página principal haciendo clic en “Sign Up” y completando el formulario.

### 5.2 ¿Olvidé mi contraseña?

Usá la opción “Forgot Password” para recibir un email de recuperación.

### 5.3 ¿Puedo cancelar mi suscripción?

Sí, en cualquier momento desde el panel de usuario.

### 5.4 ¿Qué métodos de pago aceptan?

- Tarjetas de crédito
- Transferencias bancarias
- PayPal

### 5.5 ¿Hay soporte técnico?

Sí, 24/7 vía chat y email.

---

## 6. Procedimientos Internos

### 6.1 Deploy de Producción

1. Merge a main branch
2. Ejecutar tests automáticos
3. Deploy automático vía CI/CD
4. Verificación post-deploy

### 6.2 Manejo de Incidentes

- Clasificación por severidad (Alta, Media, Baja)
- Respuesta inicial < 1 hora
- Post-mortem obligatorio

### 6.3 Code Review

- Mínimo 1 aprobación
- Cumplimiento de guidelines
- Tests obligatorios

---

## 7. Seguridad

### 7.1 Acceso

- Autenticación obligatoria
- MFA recomendado

### 7.2 Datos

- Encriptación en tránsito (HTTPS)
- Encriptación en reposo

### 7.3 Auditoría

Logs almacenados por 90 días.

---

## 8. Integraciones

### 8.1 API Externa

Permite integrar:

- CRM
- ERPs
- Sistemas de marketing

### 8.2 Webhooks

Eventos disponibles:

- user.created
- subscription.updated

---

## 9. Escalabilidad

- Auto-scaling en AWS
- Balanceadores de carga
- Monitoreo con métricas en tiempo real

---

## 10. Soporte y Contacto

- Email: [support@technova.com](mailto:support@technova.com)
- Chat en vivo
- SLA: respuesta en < 24h

---

## 11. Consideraciones Finales

Este documento está diseñado para ser utilizado como base de conocimiento. Se recomienda mantenerlo actualizado y expandirlo con nuevos casos de uso, errores comunes y mejoras del sistema.

---

## 12. Onboarding de Nuevos Empleados

### 12.1 Primer Día

Durante el primer día, el nuevo ingreso recibe acceso al correo corporativo, al gestor de tareas, al repositorio de código y a las plataformas de comunicación interna. También se agenda una reunión de bienvenida con RRHH y con el líder técnico o funcional del equipo.

### 12.2 Primera Semana

Objetivos esperados en la primera semana:

- Conocer el producto y sus módulos principales.
- Revisar documentación técnica y políticas internas.
- Configurar entorno local de desarrollo.
- Completar una tarea guiada de baja complejidad.

El líder de equipo debe validar que el onboarding avance según lo previsto y resolver bloqueos tempranos para reducir el tiempo hasta la primera contribución productiva.

### 12.3 Primer Mes

Durante el primer mes se espera que el empleado participe en planning, daily y retrospectivas, además de tomar ownership de tickets pequeños o medianos. Al cierre del mes se realiza una revisión de adaptación para identificar fortalezas, oportunidades de mejora y necesidades de capacitación.

---

## 13. Facturación y Suscripciones

### 13.1 Planes Disponibles

TechNova ofrece tres planes comerciales:

- Plan Starter: orientado a equipos pequeños con funcionalidades esenciales.
- Plan Growth: pensado para empresas medianas con necesidad de automatización.
- Plan Enterprise: diseñado para organizaciones grandes con requerimientos avanzados de seguridad, auditoría y soporte dedicado.

### 13.2 Ciclo de Facturación

La facturación puede ser mensual o anual. La opción anual incluye descuento y prioridad en soporte técnico. Las facturas se emiten automáticamente al inicio de cada ciclo y se envían al correo administrativo configurado en la cuenta.

### 13.3 Gestión de Pagos Fallidos

Cuando un pago falla, se activa un proceso de reintento automático. Si el problema persiste, se notifica al cliente y se otorga una ventana de gracia limitada para regularizar el cobro. Finalizado ese plazo, algunas funcionalidades pueden quedar restringidas hasta que se confirme el pago.

### 13.4 Reembolsos

Los reembolsos se evalúan según el tipo de plan y el tiempo transcurrido desde la contratación. En general, no se realizan devoluciones parciales por periodos ya consumidos, salvo excepciones aprobadas por el equipo de Customer Success.

---

## 14. Troubleshooting y Preguntas Operativas

### 14.1 No puedo iniciar sesión

Pasos recomendados:

1. Verificar usuario y contraseña.
2. Revisar si hay bloqueo por intentos fallidos.
3. Confirmar recepción del código MFA si está habilitado.
4. Restablecer contraseña desde “Forgot Password”.
5. Contactar soporte si el problema continúa.

### 14.2 El dashboard carga lento

Acciones sugeridas:

- Confirmar estado de la conexión a internet.
- Validar si hay filtros excesivamente amplios.
- Revisar incidentes abiertos en la página de estado.
- Consultar al equipo técnico para análisis de performance.

### 14.3 No recibo webhooks

Checklist de diagnóstico:

- Verificar que la URL de destino esté activa y responda código 2xx.
- Confirmar que el evento esté suscripto en la configuración.
- Revisar logs de entrega y posibles reintentos fallidos.
- Asegurar que no haya bloqueos por firewall o rate limits.

### 14.4 Error 401 en la API

Causas frecuentes:

- Token expirado.
- Token mal formado.
- Falta de permisos del rol asociado.

Solución recomendada: refrescar token, validar scopes y revisar configuración de autorización del cliente.

---

## 15. Glosario Rápido

- Tenant: espacio aislado de datos para cada cliente.
- SLA: acuerdo de nivel de servicio con tiempos de respuesta comprometidos.
- CI/CD: integración y despliegue continuos automatizados.
- MFA: autenticación multifactor para mayor seguridad.
- Webhook: notificación HTTP enviada por evento.
- Post-mortem: análisis posterior a incidentes para prevenir recurrencias.

Este glosario permite estandarizar términos y mejorar la comprensión entre equipos técnicos, operativos y de negocio.

Fin del documento.
