# Módulo de Gestión de Proyectos – Odoo Community

Este módulo módulo primitivo desarrollado para Odoo Community es un proyecto académico destinado a evaluar que las competencias obtenidas en clase sobre los conceptos más básicos y generales del desarrollo de aplicativos para esta tecnología.

EL módulo fue ideado para ofrecer una solución para la **gestión de proyectos empresariales** orientada a **empresas de servicios informáticos**. Fue desarrollado como una prueba conceptual con integración completa en Odoo y desplegado en entorno Docker.

## 🚀 Funcionalidades principales

- Registro de **empresas contratantes** con sus datos y logotipo.

![Vista de Empresas](image.png)

- Gestión de **proyectos** asociados a cada empresa.

![Vista de Gestión de Proyectos](image-1.png)

- Creación y asignación de **tareas** a programadores, con estados y fechas límite.

![Vista de asignación de tareas](image-2.png)

- División de tareas en **subtareas** con seguimiento independiente.

![Vista de subtareas](image-3.png)

- Generación de **informes en PDF** detallados sobre proyectos y tareas por empresa.

![Informe generado](image-4.png)

- Gestión de **roles de usuario** con permisos diferenciados por perfil.

## 🧱 Modelos definidos

- **`gestion.empresas`**: Empresas que contratan proyectos.
- **`project.project`** (extendido): Asociado a una empresa, incluye tareas personalizadas.
- **`gestion.tareas`**: Tareas asignadas a programadores.
- **`gestion.subtareas`**: Subdivisiones de tareas.
- **`gestion.estados`**: Estados configurables para tareas y subtareas.

## 👤 Roles definidos

- **Administrador**: Acceso total.
- **Jefe de proyectos**: Accede a empresas, proyectos y tareas.
- **Analista**: Consulta empresas y proyectos, puede crear tareas.
- **Programador**: Solo puede ver y modificar sus propias tareas.

## 📄 Informes

Se genera un informe PDF por empresa (`Informe de Empresas`) que incluye:
- Información básica de la empresa.
- Proyectos asociados con fechas y responsables.
- Listado de tareas y programadores asignados.