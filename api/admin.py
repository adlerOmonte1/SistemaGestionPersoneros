from django.contrib import admin
from .models import (
    Departamento, Provincia, Distrito, Zona,
    Rol, Usuario, UsuarioRol, Coordinador,
    TipoActorPolitico, ComiteBase,
    Interesado, Interaccion,
    TipoEvento, Evento, Participacion,
    PostulacionPersonero,
    Capacitacion, PostulacionCapacitacion,
    Evaluacion, IntentoEvaluacion,
    Credencial,
    CentroVotacion, MesaSufragio,
    TipoAsignacion, AsignacionPersonero,
)


# ==========================================
# UBIGEO
# ==========================================

@admin.register(Departamento)
class DepartamentoAdmin(admin.ModelAdmin):
    list_display  = ('id', 'nombre')
    search_fields = ('nombre',)
    ordering      = ('nombre',)


@admin.register(Provincia)
class ProvinciaAdmin(admin.ModelAdmin):
    list_display  = ('id', 'nombre', 'departamento')
    list_filter   = ('departamento',)
    search_fields = ('nombre',)
    ordering      = ('departamento__nombre', 'nombre')


@admin.register(Distrito)
class DistritoAdmin(admin.ModelAdmin):
    list_display  = ('id', 'nombre', 'provincia')
    list_filter   = ('provincia__departamento', 'provincia')
    search_fields = ('nombre',)
    ordering      = ('provincia__nombre', 'nombre')


@admin.register(Zona)
class ZonaAdmin(admin.ModelAdmin):
    list_display  = ('id', 'nombre', 'tipo', 'distrito')
    list_filter   = ('tipo', 'distrito__provincia')
    search_fields = ('nombre',)
    ordering      = ('distrito__nombre', 'nombre')


# ==========================================
# SEGURIDAD
# ==========================================

@admin.register(Rol)
class RolAdmin(admin.ModelAdmin):
    list_display  = ('id', 'nombre')
    search_fields = ('nombre',)


class UsuarioRolInline(admin.TabularInline):
    model = UsuarioRol
    extra = 1


@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display   = ('id', 'nombres', 'apellidos', 'correo', 'estado', 'fecha_registro')
    list_filter    = ('estado',)
    search_fields  = ('nombres', 'apellidos', 'correo')
    ordering       = ('-fecha_registro',)
    readonly_fields = ('fecha_registro',)
    inlines        = [UsuarioRolInline]


@admin.register(UsuarioRol)
class UsuarioRolAdmin(admin.ModelAdmin):
    list_display = ('id', 'usuario', 'rol')
    list_filter  = ('rol',)


@admin.register(Coordinador)
class CoordinadorAdmin(admin.ModelAdmin):
    list_display  = ('id', 'usuario', 'zona')
    list_filter   = ('zona',)
    search_fields = ('usuario__nombres', 'usuario__apellidos')


# ==========================================
# ORGANIZACIÓN POLÍTICA
# ==========================================

@admin.register(TipoActorPolitico)
class TipoActorPoliticoAdmin(admin.ModelAdmin):
    list_display  = ('id', 'nombre')
    search_fields = ('nombre',)


@admin.register(ComiteBase)
class ComiteBaseAdmin(admin.ModelAdmin):
    list_display  = ('id', 'nombre', 'zona', 'responsable')
    list_filter   = ('zona',)
    search_fields = ('nombre', 'responsable')


# ==========================================
# INTERESADOS
# ==========================================

class InteraccionInline(admin.TabularInline):
    model   = Interaccion
    extra   = 0
    fields  = ('tipo', 'observacion', 'fecha')
    readonly_fields = ('fecha',)


class ParticipacionInline(admin.TabularInline):
    model   = Participacion
    extra   = 0
    fields  = ('evento', 'tipo_contacto', 'grado_incidencia', 'fecha')
    readonly_fields = ('fecha',)


@admin.register(Interesado)
class InteresadoAdmin(admin.ModelAdmin):
    list_display   = ('id', 'nombres', 'apellidos', 'dni', 'telefono', 'estado', 'coordinador', 'fecha_registro')
    list_filter    = ('estado', 'tipo_actor', 'coordinador')
    search_fields  = ('nombres', 'apellidos', 'dni', 'correo', 'telefono')
    ordering       = ('-fecha_registro',)
    readonly_fields = ('fecha_registro',)
    inlines        = [InteraccionInline, ParticipacionInline]
    fieldsets = (
        ('Datos Personales', {
            'fields': ('dni', 'nombres', 'apellidos', 'telefono', 'correo', 'direccion')
        }),
        ('Clasificación', {
            'fields': ('coordinador', 'tipo_actor', 'comite', 'estado')
        }),
        ('Auditoría', {
            'fields': ('fecha_registro',),
            'classes': ('collapse',)
        }),
    )


# ==========================================
# INTERACCIONES
# ==========================================

@admin.register(Interaccion)
class InteraccionAdmin(admin.ModelAdmin):
    list_display  = ('id', 'interesado', 'tipo', 'fecha')
    list_filter   = ('tipo',)
    search_fields = ('interesado__nombres', 'interesado__apellidos')
    ordering      = ('-fecha',)
    readonly_fields = ('fecha',)


# ==========================================
# EVENTOS
# ==========================================

@admin.register(TipoEvento)
class TipoEventoAdmin(admin.ModelAdmin):
    list_display  = ('id', 'nombre')
    search_fields = ('nombre',)


@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display  = ('id', 'nombre', 'tipo_evento', 'fecha_inicio', 'fecha_fin', 'lugar')
    list_filter   = ('tipo_evento',)
    search_fields = ('nombre', 'lugar')
    ordering      = ('-fecha_inicio',)


# ==========================================
# PARTICIPACIÓN
# ==========================================

@admin.register(Participacion)
class ParticipacionAdmin(admin.ModelAdmin):
    list_display  = ('id', 'interesado', 'evento', 'grado_incidencia', 'nivel_participacion', 'fecha')
    list_filter   = ('grado_incidencia', 'evento')
    search_fields = ('interesado__nombres', 'interesado__apellidos')
    ordering      = ('-fecha',)
    readonly_fields = ('fecha',)


# ==========================================
# POSTULACIÓN
# ==========================================

class PostulacionCapacitacionInline(admin.TabularInline):
    model   = PostulacionCapacitacion
    extra   = 0
    fields  = ('capacitacion', 'completado', 'fecha_completado')


class IntentoEvaluacionInline(admin.TabularInline):
    model   = IntentoEvaluacion
    extra   = 0
    fields  = ('evaluacion', 'nota', 'aprobado', 'fecha')
    readonly_fields = ('fecha',)


class AsignacionInline(admin.TabularInline):
    model   = AsignacionPersonero
    extra   = 0
    fields  = ('tipo_asignacion', 'estado', 'provincia', 'distrito', 'zona', 'centro_votacion', 'mesa')


@admin.register(PostulacionPersonero)
class PostulacionPersoneroAdmin(admin.ModelAdmin):
    list_display   = ('id', 'interesado', 'estado', 'transporte_propio', 'disponibilidad', 'fecha_postulacion')
    list_filter    = ('estado', 'transporte_propio')
    search_fields  = ('interesado__nombres', 'interesado__apellidos', 'interesado__dni')
    ordering       = ('-fecha_postulacion',)
    readonly_fields = ('fecha_postulacion',)
    inlines        = [PostulacionCapacitacionInline, IntentoEvaluacionInline, AsignacionInline]
    fieldsets = (
        ('Postulante', {
            'fields': ('interesado',)
        }),
        ('Detalles', {
            'fields': ('experiencia', 'disponibilidad', 'transporte_propio')
        }),
        ('Estado', {
            'fields': ('estado', 'fecha_postulacion')
        }),
    )


# ==========================================
# CAPACITACIÓN VIRTUAL
# ==========================================

@admin.register(Capacitacion)
class CapacitacionAdmin(admin.ModelAdmin):
    list_display  = ('id', 'nombre', 'duracion_minutos', 'estado')
    list_filter   = ('estado',)
    search_fields = ('nombre',)


@admin.register(PostulacionCapacitacion)
class PostulacionCapacitacionAdmin(admin.ModelAdmin):
    list_display  = ('id', 'postulacion', 'capacitacion', 'completado', 'fecha_completado')
    list_filter   = ('completado', 'capacitacion')
    search_fields = ('postulacion__interesado__nombres',)


# ==========================================
# TEST / EVALUACIÓN
# ==========================================

@admin.register(Evaluacion)
class EvaluacionAdmin(admin.ModelAdmin):
    list_display  = ('id', 'nombre', 'nota_minima')
    search_fields = ('nombre',)


@admin.register(IntentoEvaluacion)
class IntentoEvaluacionAdmin(admin.ModelAdmin):
    list_display  = ('id', 'postulacion', 'evaluacion', 'nota', 'aprobado', 'fecha')
    list_filter   = ('aprobado', 'evaluacion')
    search_fields = ('postulacion__interesado__nombres',)
    ordering      = ('-fecha',)
    readonly_fields = ('fecha',)


# ==========================================
# CREDENCIAL
# ==========================================

@admin.register(Credencial)
class CredencialAdmin(admin.ModelAdmin):
    list_display  = ('id', 'postulacion', 'codigo_qr', 'fecha_emision', 'fecha_vencimiento', 'estado')
    list_filter   = ('estado',)
    search_fields = ('postulacion__interesado__nombres', 'codigo_qr')


# ==========================================
# ESTRUCTURA ELECTORAL
# ==========================================

class MesaSufragioInline(admin.TabularInline):
    model  = MesaSufragio
    extra  = 0
    fields = ('codigo_mesa', 'electores')


@admin.register(CentroVotacion)
class CentroVotacionAdmin(admin.ModelAdmin):
    list_display  = ('id', 'nombre', 'zona', 'direccion', 'latitud', 'longitud')
    list_filter   = ('zona',)
    search_fields = ('nombre', 'direccion')
    inlines       = [MesaSufragioInline]


@admin.register(MesaSufragio)
class MesaSufragioAdmin(admin.ModelAdmin):
    list_display  = ('id', 'codigo_mesa', 'centro_votacion', 'electores')
    list_filter   = ('centro_votacion',)
    search_fields = ('codigo_mesa',)


# ==========================================
# ASIGNACIÓN
# ==========================================

@admin.register(TipoAsignacion)
class TipoAsignacionAdmin(admin.ModelAdmin):
    list_display  = ('id', 'nombre')
    search_fields = ('nombre',)


@admin.register(AsignacionPersonero)
class AsignacionPersoneroAdmin(admin.ModelAdmin):
    list_display  = ('id', 'postulacion', 'tipo_asignacion', 'estado', 'provincia', 'distrito', 'zona', 'mesa', 'fecha_asignacion')
    list_filter   = ('estado', 'tipo_asignacion', 'provincia', 'distrito')
    search_fields = ('postulacion__interesado__nombres', 'postulacion__interesado__apellidos')
    ordering      = ('-fecha_asignacion',)
    readonly_fields = ('fecha_asignacion',)
    fieldsets = (
        ('Personero', {
            'fields': ('postulacion', 'tipo_asignacion', 'estado')
        }),
        ('Ubicación', {
            'fields': ('provincia', 'distrito', 'zona', 'centro_votacion', 'mesa')
        }),
        ('Auditoría', {
            'fields': ('fecha_asignacion',),
            'classes': ('collapse',)
        }),
    )