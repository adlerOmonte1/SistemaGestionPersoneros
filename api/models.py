from django.db import models


# ==========================================
# UBIGEO
# ==========================================

class Departamento(models.Model):
    nombre = models.CharField(max_length=100, unique=True)

    class Meta:
        db_table = 'departamento'
        verbose_name = 'Departamento'
        verbose_name_plural = 'Departamentos'

    def __str__(self):
        return self.nombre


class Provincia(models.Model):
    departamento = models.ForeignKey(
        Departamento,
        on_delete=models.RESTRICT,
        related_name='provincias'
    )
    nombre = models.CharField(max_length=100)

    class Meta:
        db_table = 'provincia'
        verbose_name = 'Provincia'
        verbose_name_plural = 'Provincias'

    def __str__(self):
        return self.nombre


class Distrito(models.Model):
    provincia = models.ForeignKey(
        Provincia,
        on_delete=models.RESTRICT,
        related_name='distritos'
    )
    nombre = models.CharField(max_length=100)

    class Meta:
        db_table = 'distrito'
        verbose_name = 'Distrito'
        verbose_name_plural = 'Distritos'

    def __str__(self):
        return self.nombre


class Zona(models.Model):
    class TipoZona(models.TextChoices):
        CENTRO_POBLADO = 'CENTRO_POBLADO', 'Centro Poblado'
        CASERIO        = 'CASERIO',        'Caserío'
        BARRIO         = 'BARRIO',         'Barrio'
        URBANIZACION   = 'URBANIZACION',   'Urbanización'
        SECTOR         = 'SECTOR',         'Sector'

    distrito = models.ForeignKey(
        Distrito,
        on_delete=models.RESTRICT,
        related_name='zonas'
    )
    nombre = models.CharField(max_length=150)
    tipo   = models.CharField(max_length=20, choices=TipoZona.choices, null=True, blank=True)

    class Meta:
        db_table = 'zona'
        verbose_name = 'Zona'
        verbose_name_plural = 'Zonas'

    def __str__(self):
        return f'{self.nombre} ({self.tipo})'


# ==========================================
# SEGURIDAD
# ==========================================

class Rol(models.Model):
    nombre = models.CharField(max_length=50, unique=True)

    class Meta:
        db_table = 'rol'
        verbose_name = 'Rol'
        verbose_name_plural = 'Roles'

    def __str__(self):
        return self.nombre


class Usuario(models.Model):
    nombres          = models.CharField(max_length=100)
    apellidos        = models.CharField(max_length=100)
    correo           = models.EmailField(max_length=150, unique=True)
    password         = models.CharField(max_length=255)
    telefono         = models.CharField(max_length=20, null=True, blank=True)
    estado           = models.BooleanField(default=True)
    fecha_registro   = models.DateTimeField(auto_now_add=True)
    roles            = models.ManyToManyField(Rol, through='UsuarioRol', related_name='usuarios')

    class Meta:
        db_table = 'usuario'
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'

    def __str__(self):
        return f'{self.nombres} {self.apellidos}'


class UsuarioRol(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    rol     = models.ForeignKey(Rol,     on_delete=models.CASCADE)

    class Meta:
        db_table        = 'usuario_rol'
        unique_together = ('usuario', 'rol')
        verbose_name    = 'Usuario-Rol'

    def __str__(self):
        return f'{self.usuario} → {self.rol}'


class Coordinador(models.Model):
    usuario = models.OneToOneField(
        Usuario,
        on_delete=models.RESTRICT,
        related_name='coordinador'
    )
    zona = models.ForeignKey(
        Zona,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='coordinadores'
    )

    class Meta:
        db_table = 'coordinador'
        verbose_name = 'Coordinador'
        verbose_name_plural = 'Coordinadores'

    def __str__(self):
        return str(self.usuario)


# ==========================================
# ORGANIZACIÓN POLÍTICA
# ==========================================

class TipoActorPolitico(models.Model):
    nombre      = models.CharField(max_length=100)
    descripcion = models.TextField(null=True, blank=True)

    class Meta:
        db_table = 'tipo_actor_politico'
        verbose_name = 'Tipo Actor Político'
        verbose_name_plural = 'Tipos Actor Político'

    def __str__(self):
        return self.nombre


class ComiteBase(models.Model):
    zona        = models.ForeignKey(Zona, on_delete=models.RESTRICT, related_name='comites')
    nombre      = models.CharField(max_length=150)
    responsable = models.CharField(max_length=150, null=True, blank=True)
    observacion = models.TextField(null=True, blank=True)

    class Meta:
        db_table = 'comite_base'
        verbose_name = 'Comité Base'
        verbose_name_plural = 'Comités Base'

    def __str__(self):
        return self.nombre


# ==========================================
# INTERESADOS
# ==========================================

class Interesado(models.Model):
    class EstadoInteresado(models.TextChoices):
        INTERESADO  = 'INTERESADO',  'Interesado'
        PARTICIPANTE = 'PARTICIPANTE', 'Participante'
        POSTULANTE  = 'POSTULANTE',  'Postulante'
        PERSONERO   = 'PERSONERO',   'Personero'

    coordinador    = models.ForeignKey(Coordinador,        on_delete=models.RESTRICT, related_name='interesados')
    tipo_actor     = models.ForeignKey(TipoActorPolitico,  on_delete=models.RESTRICT, related_name='interesados')
    comite         = models.ForeignKey(ComiteBase,         on_delete=models.SET_NULL, null=True, blank=True, related_name='interesados')

    dni            = models.CharField(max_length=8, unique=True, null=True, blank=True)
    nombres        = models.CharField(max_length=100)
    apellidos      = models.CharField(max_length=100)
    telefono       = models.CharField(max_length=20,  null=True, blank=True)
    correo         = models.EmailField(max_length=150, null=True, blank=True)
    direccion      = models.CharField(max_length=255, null=True, blank=True)
    estado         = models.CharField(max_length=20, choices=EstadoInteresado.choices, default=EstadoInteresado.INTERESADO)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'interesado'
        verbose_name = 'Interesado'
        verbose_name_plural = 'Interesados'

    def __str__(self):
        return f'{self.nombres} {self.apellidos}'


# ==========================================
# INTERACCIONES
# ==========================================

class Interaccion(models.Model):
    class TipoInteraccion(models.TextChoices):
        LLAMADA  = 'LLAMADA',  'Llamada'
        WHATSAPP = 'WHATSAPP', 'WhatsApp'
        VISITA   = 'VISITA',   'Visita'
        REUNION  = 'REUNION',  'Reunión'

    interesado  = models.ForeignKey(Interesado, on_delete=models.CASCADE, related_name='interacciones')
    tipo        = models.CharField(max_length=20, choices=TipoInteraccion.choices)
    observacion = models.TextField(null=True, blank=True)
    fecha       = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'interaccion'
        verbose_name = 'Interacción'
        verbose_name_plural = 'Interacciones'

    def __str__(self):
        return f'{self.tipo} – {self.interesado}'


# ==========================================
# EVENTOS
# ==========================================

class TipoEvento(models.Model):
    nombre = models.CharField(max_length=100)

    class Meta:
        db_table = 'tipo_evento'
        verbose_name = 'Tipo de Evento'
        verbose_name_plural = 'Tipos de Evento'

    def __str__(self):
        return self.nombre


class Evento(models.Model):
    tipo_evento  = models.ForeignKey(TipoEvento, on_delete=models.RESTRICT, related_name='eventos')
    nombre       = models.CharField(max_length=200)
    descripcion  = models.TextField(null=True, blank=True)
    fecha_inicio = models.DateTimeField(null=True, blank=True)
    fecha_fin    = models.DateTimeField(null=True, blank=True)
    lugar        = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'evento'
        verbose_name = 'Evento'
        verbose_name_plural = 'Eventos'

    def __str__(self):
        return self.nombre


# ==========================================
# PARTICIPACIÓN
# ==========================================

class Participacion(models.Model):
    class GradoIncidencia(models.TextChoices):
        BAJO  = 'BAJO',  'Bajo'
        MEDIO = 'MEDIO', 'Medio'
        ALTO  = 'ALTO',  'Alto'

    interesado          = models.ForeignKey(Interesado, on_delete=models.CASCADE, related_name='participaciones')
    evento              = models.ForeignKey(Evento,     on_delete=models.CASCADE, related_name='participaciones')
    tipo_contacto       = models.CharField(max_length=100, null=True, blank=True)
    resultado           = models.CharField(max_length=255, null=True, blank=True)
    nivel_participacion = models.IntegerField(null=True, blank=True)
    grado_incidencia    = models.CharField(max_length=10, choices=GradoIncidencia.choices, null=True, blank=True)
    observacion         = models.TextField(null=True, blank=True)
    fecha               = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'participacion'
        verbose_name = 'Participación'
        verbose_name_plural = 'Participaciones'

    def __str__(self):
        return f'{self.interesado} en {self.evento}'


# ==========================================
# POSTULACIÓN
# ==========================================

class PostulacionPersonero(models.Model):
    class EstadoPostulacion(models.TextChoices):
        PENDIENTE = 'PENDIENTE', 'Pendiente'
        APROBADO  = 'APROBADO',  'Aprobado'
        RECHAZADO = 'RECHAZADO', 'Rechazado'

    interesado        = models.OneToOneField(Interesado, on_delete=models.CASCADE, related_name='postulacion')
    experiencia       = models.TextField(null=True, blank=True)
    disponibilidad    = models.CharField(max_length=100, null=True, blank=True)
    transporte_propio = models.BooleanField(default=False)
    estado            = models.CharField(max_length=20, choices=EstadoPostulacion.choices, default=EstadoPostulacion.PENDIENTE)
    fecha_postulacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'postulacion_personero'
        verbose_name = 'Postulación Personero'
        verbose_name_plural = 'Postulaciones Personero'

    def __str__(self):
        return f'Postulación de {self.interesado}'


# ==========================================
# CAPACITACIÓN VIRTUAL
# ==========================================

class Capacitacion(models.Model):
    nombre            = models.CharField(max_length=200)
    descripcion       = models.TextField(null=True, blank=True)
    url_video         = models.URLField(max_length=500, null=True, blank=True)
    duracion_minutos  = models.IntegerField(null=True, blank=True)
    estado            = models.BooleanField(default=True)

    class Meta:
        db_table = 'capacitacion'
        verbose_name = 'Capacitación'
        verbose_name_plural = 'Capacitaciones'

    def __str__(self):
        return self.nombre


class PostulacionCapacitacion(models.Model):
    postulacion      = models.ForeignKey(PostulacionPersonero, on_delete=models.CASCADE, related_name='capacitaciones')
    capacitacion     = models.ForeignKey(Capacitacion,         on_delete=models.CASCADE, related_name='postulaciones')
    completado       = models.BooleanField(default=False)
    fecha_completado = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'postulacion_capacitacion'
        verbose_name = 'Capacitación de Postulación'
        verbose_name_plural = 'Capacitaciones de Postulación'

    def __str__(self):
        return f'{self.postulacion} – {self.capacitacion}'


# ==========================================
# TEST / EVALUACIÓN
# ==========================================

class Evaluacion(models.Model):
    nombre       = models.CharField(max_length=200, null=True, blank=True)
    descripcion  = models.TextField(null=True, blank=True)
    nota_minima  = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)

    class Meta:
        db_table = 'evaluacion'
        verbose_name = 'Evaluación'
        verbose_name_plural = 'Evaluaciones'

    def __str__(self):
        return self.nombre or f'Evaluación #{self.pk}'


class IntentoEvaluacion(models.Model):
    postulacion = models.ForeignKey(PostulacionPersonero, on_delete=models.CASCADE, related_name='intentos')
    evaluacion  = models.ForeignKey(Evaluacion,           on_delete=models.CASCADE, related_name='intentos')
    nota        = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    aprobado    = models.BooleanField(null=True, blank=True)
    fecha       = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'intento_evaluacion'
        verbose_name = 'Intento de Evaluación'
        verbose_name_plural = 'Intentos de Evaluación'

    def __str__(self):
        return f'{self.postulacion} – {self.evaluacion} ({self.nota})'


# ==========================================
# CREDENCIAL
# ==========================================

class Credencial(models.Model):
    postulacion      = models.OneToOneField(PostulacionPersonero, on_delete=models.CASCADE, related_name='credencial')
    codigo_qr        = models.CharField(max_length=255, null=True, blank=True)
    fecha_emision    = models.DateTimeField(null=True, blank=True)
    fecha_vencimiento = models.DateTimeField(null=True, blank=True)
    estado           = models.BooleanField(default=True)

    class Meta:
        db_table = 'credencial'
        verbose_name = 'Credencial'
        verbose_name_plural = 'Credenciales'

    def __str__(self):
        return f'Credencial de {self.postulacion}'


# ==========================================
# ESTRUCTURA ELECTORAL
# ==========================================

class CentroVotacion(models.Model):
    zona      = models.ForeignKey(Zona, on_delete=models.RESTRICT, related_name='centros_votacion')
    nombre    = models.CharField(max_length=200, null=True, blank=True)
    direccion = models.CharField(max_length=255, null=True, blank=True)
    latitud   = models.DecimalField(max_digits=10, decimal_places=8, null=True, blank=True)
    longitud  = models.DecimalField(max_digits=11, decimal_places=8, null=True, blank=True)

    class Meta:
        db_table = 'centro_votacion'
        verbose_name = 'Centro de Votación'
        verbose_name_plural = 'Centros de Votación'

    def __str__(self):
        return self.nombre or f'Centro #{self.pk}'


class MesaSufragio(models.Model):
    centro_votacion = models.ForeignKey(CentroVotacion, on_delete=models.CASCADE, related_name='mesas')
    codigo_mesa     = models.CharField(max_length=20, unique=True)
    electores       = models.IntegerField(null=True, blank=True)

    class Meta:
        db_table = 'mesa_sufragio'
        verbose_name = 'Mesa de Sufragio'
        verbose_name_plural = 'Mesas de Sufragio'

    def __str__(self):
        return self.codigo_mesa


# ==========================================
# ASIGNACIÓN
# ==========================================

class TipoAsignacion(models.Model):
    nombre = models.CharField(max_length=100)

    class Meta:
        db_table = 'tipo_asignacion'
        verbose_name = 'Tipo de Asignación'
        verbose_name_plural = 'Tipos de Asignación'

    def __str__(self):
        return self.nombre


class AsignacionPersonero(models.Model):
    class EstadoAsignacion(models.TextChoices):
        ASIGNADO   = 'ASIGNADO',   'Asignado'
        CONFIRMADO = 'CONFIRMADO', 'Confirmado'
        RECHAZADO  = 'RECHAZADO',  'Rechazado'

    postulacion      = models.ForeignKey(PostulacionPersonero, on_delete=models.CASCADE,    related_name='asignaciones')
    tipo_asignacion  = models.ForeignKey(TipoAsignacion,       on_delete=models.RESTRICT,   related_name='asignaciones')
    provincia        = models.ForeignKey(Provincia,            on_delete=models.SET_NULL,   null=True, blank=True, related_name='asignaciones')
    distrito         = models.ForeignKey(Distrito,             on_delete=models.SET_NULL,   null=True, blank=True, related_name='asignaciones')
    zona             = models.ForeignKey(Zona,                 on_delete=models.SET_NULL,   null=True, blank=True, related_name='asignaciones')
    centro_votacion  = models.ForeignKey(CentroVotacion,       on_delete=models.SET_NULL,   null=True, blank=True, related_name='asignaciones')
    mesa             = models.ForeignKey(MesaSufragio,         on_delete=models.SET_NULL,   null=True, blank=True, related_name='asignaciones')
    fecha_asignacion = models.DateTimeField(auto_now_add=True)
    estado           = models.CharField(max_length=20, choices=EstadoAsignacion.choices, default=EstadoAsignacion.ASIGNADO)

    class Meta:
        db_table = 'asignacion_personero'
        verbose_name = 'Asignación Personero'
        verbose_name_plural = 'Asignaciones Personero'

    def __str__(self):
        return f'{self.postulacion} → {self.tipo_asignacion} [{self.estado}]'