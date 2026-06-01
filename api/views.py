from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend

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
from .serializers import (
    DepartamentoSerializer, ProvinciaSerializer, DistritoSerializer, ZonaSerializer,
    RolSerializer, UsuarioSerializer, UsuarioRolSerializer, CoordinadorSerializer,
    TipoActorPoliticoSerializer, ComiteBaseSerializer,
    InteresadoSerializer, InteraccionSerializer,
    TipoEventoSerializer, EventoSerializer, ParticipacionSerializer,
    PostulacionPersoneroSerializer,
    CapacitacionSerializer, PostulacionCapacitacionSerializer,
    EvaluacionSerializer, IntentoEvaluacionSerializer,
    CredencialSerializer,
    CentroVotacionSerializer, MesaSufragioSerializer,
    TipoAsignacionSerializer, AsignacionPersoneroSerializer,
)


# ==========================================
# UBIGEO
# ==========================================

class DepartamentoViewSet(viewsets.ModelViewSet):
    queryset         = Departamento.objects.all()
    serializer_class = DepartamentoSerializer
    filter_backends  = [filters.SearchFilter, filters.OrderingFilter]
    search_fields    = ['nombre']
    ordering_fields  = ['nombre']
    ordering         = ['nombre']


class ProvinciaViewSet(viewsets.ModelViewSet):
    queryset         = Provincia.objects.select_related('departamento').all()
    serializer_class = ProvinciaSerializer
    filter_backends  = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['departamento']
    search_fields    = ['nombre']
    ordering_fields  = ['nombre']
    ordering         = ['nombre']


class DistritoViewSet(viewsets.ModelViewSet):
    queryset         = Distrito.objects.select_related('provincia').all()
    serializer_class = DistritoSerializer
    filter_backends  = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['provincia']
    search_fields    = ['nombre']
    ordering_fields  = ['nombre']
    ordering         = ['nombre']


class ZonaViewSet(viewsets.ModelViewSet):
    queryset         = Zona.objects.select_related('distrito').all()
    serializer_class = ZonaSerializer
    filter_backends  = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['distrito', 'tipo']
    search_fields    = ['nombre']
    ordering_fields  = ['nombre']
    ordering         = ['nombre']


# ==========================================
# SEGURIDAD
# ==========================================

class RolViewSet(viewsets.ModelViewSet):
    queryset         = Rol.objects.all()
    serializer_class = RolSerializer
    filter_backends  = [filters.SearchFilter]
    search_fields    = ['nombre']


class UsuarioViewSet(viewsets.ModelViewSet):
    queryset         = Usuario.objects.all()
    serializer_class = UsuarioSerializer
    filter_backends  = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['estado']
    search_fields    = ['nombres', 'apellidos', 'correo']
    ordering_fields  = ['fecha_registro', 'apellidos']
    ordering         = ['-fecha_registro']


class UsuarioRolViewSet(viewsets.ModelViewSet):
    queryset         = UsuarioRol.objects.select_related('usuario', 'rol').all()
    serializer_class = UsuarioRolSerializer
    filter_backends  = [DjangoFilterBackend]
    filterset_fields = ['usuario', 'rol']


class CoordinadorViewSet(viewsets.ModelViewSet):
    queryset         = Coordinador.objects.select_related('usuario', 'zona').all()
    serializer_class = CoordinadorSerializer
    filter_backends  = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['zona']
    search_fields    = ['usuario__nombres', 'usuario__apellidos']


# ==========================================
# ORGANIZACIÓN POLÍTICA
# ==========================================

class TipoActorPoliticoViewSet(viewsets.ModelViewSet):
    queryset         = TipoActorPolitico.objects.all()
    serializer_class = TipoActorPoliticoSerializer
    filter_backends  = [filters.SearchFilter]
    search_fields    = ['nombre']


class ComiteBaseViewSet(viewsets.ModelViewSet):
    queryset         = ComiteBase.objects.select_related('zona').all()
    serializer_class = ComiteBaseSerializer
    filter_backends  = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['zona']
    search_fields    = ['nombre', 'responsable']


# ==========================================
# INTERESADOS
# ==========================================

class InteresadoViewSet(viewsets.ModelViewSet):
    queryset         = Interesado.objects.select_related('coordinador', 'tipo_actor', 'comite').all()
    serializer_class = InteresadoSerializer
    filter_backends  = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['estado', 'coordinador', 'tipo_actor', 'comite']
    search_fields    = ['nombres', 'apellidos', 'dni', 'telefono', 'correo']
    ordering_fields  = ['fecha_registro', 'apellidos', 'estado']
    ordering         = ['-fecha_registro']


# ==========================================
# INTERACCIONES
# ==========================================

class InteraccionViewSet(viewsets.ModelViewSet):
    queryset         = Interaccion.objects.select_related('interesado').all()
    serializer_class = InteraccionSerializer
    filter_backends  = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['interesado', 'tipo']
    ordering_fields  = ['fecha']
    ordering         = ['-fecha']


# ==========================================
# EVENTOS
# ==========================================

class TipoEventoViewSet(viewsets.ModelViewSet):
    queryset         = TipoEvento.objects.all()
    serializer_class = TipoEventoSerializer
    filter_backends  = [filters.SearchFilter]
    search_fields    = ['nombre']


class EventoViewSet(viewsets.ModelViewSet):
    queryset         = Evento.objects.select_related('tipo_evento').all()
    serializer_class = EventoSerializer
    filter_backends  = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['tipo_evento']
    search_fields    = ['nombre', 'lugar']
    ordering_fields  = ['fecha_inicio']
    ordering         = ['-fecha_inicio']


# ==========================================
# PARTICIPACIÓN
# ==========================================

class ParticipacionViewSet(viewsets.ModelViewSet):
    queryset         = Participacion.objects.select_related('interesado', 'evento').all()
    serializer_class = ParticipacionSerializer
    filter_backends  = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['interesado', 'evento', 'grado_incidencia']
    ordering_fields  = ['fecha']
    ordering         = ['-fecha']


# ==========================================
# POSTULACIÓN
# ==========================================

class PostulacionPersoneroViewSet(viewsets.ModelViewSet):
    queryset         = PostulacionPersonero.objects.select_related('interesado').all()
    serializer_class = PostulacionPersoneroSerializer
    filter_backends  = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['estado', 'transporte_propio']
    ordering_fields  = ['fecha_postulacion']
    ordering         = ['-fecha_postulacion']


# ==========================================
# CAPACITACIÓN VIRTUAL
# ==========================================

class CapacitacionViewSet(viewsets.ModelViewSet):
    queryset         = Capacitacion.objects.all()
    serializer_class = CapacitacionSerializer
    filter_backends  = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['estado']
    search_fields    = ['nombre']


class PostulacionCapacitacionViewSet(viewsets.ModelViewSet):
    queryset         = PostulacionCapacitacion.objects.select_related('postulacion', 'capacitacion').all()
    serializer_class = PostulacionCapacitacionSerializer
    filter_backends  = [DjangoFilterBackend]
    filterset_fields = ['postulacion', 'capacitacion', 'completado']


# ==========================================
# TEST / EVALUACIÓN
# ==========================================

class EvaluacionViewSet(viewsets.ModelViewSet):
    queryset         = Evaluacion.objects.all()
    serializer_class = EvaluacionSerializer
    filter_backends  = [filters.SearchFilter]
    search_fields    = ['nombre']


class IntentoEvaluacionViewSet(viewsets.ModelViewSet):
    queryset         = IntentoEvaluacion.objects.select_related('postulacion', 'evaluacion').all()
    serializer_class = IntentoEvaluacionSerializer
    filter_backends  = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['postulacion', 'evaluacion', 'aprobado']
    ordering_fields  = ['fecha']
    ordering         = ['-fecha']


# ==========================================
# CREDENCIAL
# ==========================================

class CredencialViewSet(viewsets.ModelViewSet):
    queryset         = Credencial.objects.select_related('postulacion').all()
    serializer_class = CredencialSerializer
    filter_backends  = [DjangoFilterBackend]
    filterset_fields = ['estado', 'postulacion']


# ==========================================
# ESTRUCTURA ELECTORAL
# ==========================================

class CentroVotacionViewSet(viewsets.ModelViewSet):
    queryset         = CentroVotacion.objects.select_related('zona').all()
    serializer_class = CentroVotacionSerializer
    filter_backends  = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['zona']
    search_fields    = ['nombre', 'direccion']


class MesaSufragioViewSet(viewsets.ModelViewSet):
    queryset         = MesaSufragio.objects.select_related('centro_votacion').all()
    serializer_class = MesaSufragioSerializer
    filter_backends  = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['centro_votacion']
    search_fields    = ['codigo_mesa']


# ==========================================
# ASIGNACIÓN
# ==========================================

class TipoAsignacionViewSet(viewsets.ModelViewSet):
    queryset         = TipoAsignacion.objects.all()
    serializer_class = TipoAsignacionSerializer
    filter_backends  = [filters.SearchFilter]
    search_fields    = ['nombre']


class AsignacionPersoneroViewSet(viewsets.ModelViewSet):
    queryset         = AsignacionPersonero.objects.select_related(
                           'postulacion', 'tipo_asignacion',
                           'provincia', 'distrito', 'zona',
                           'centro_votacion', 'mesa'
                       ).all()
    serializer_class = AsignacionPersoneroSerializer
    filter_backends  = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['estado', 'tipo_asignacion', 'provincia', 'distrito', 'zona']
    ordering_fields  = ['fecha_asignacion']
    ordering         = ['-fecha_asignacion']