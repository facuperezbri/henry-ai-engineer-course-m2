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

Fin del documento.
