from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    DepartamentoViewSet, ProvinciaViewSet, DistritoViewSet, ZonaViewSet,
    RolViewSet, UsuarioViewSet, UsuarioRolViewSet, CoordinadorViewSet,
    TipoActorPoliticoViewSet, ComiteBaseViewSet,
    InteresadoViewSet, InteraccionViewSet,
    TipoEventoViewSet, EventoViewSet, ParticipacionViewSet,
    PostulacionPersoneroViewSet,
    CapacitacionViewSet, PostulacionCapacitacionViewSet,
    EvaluacionViewSet, IntentoEvaluacionViewSet,
    CredencialViewSet,
    CentroVotacionViewSet, MesaSufragioViewSet,
    TipoAsignacionViewSet, AsignacionPersoneroViewSet,
)

router = DefaultRouter()

# Ubigeo
router.register(r'departamentos',   DepartamentoViewSet,   basename='departamento')
router.register(r'provincias',      ProvinciaViewSet,      basename='provincia')
router.register(r'distritos',       DistritoViewSet,       basename='distrito')
router.register(r'zonas',           ZonaViewSet,           basename='zona')

# Seguridad
router.register(r'roles',           RolViewSet,            basename='rol')
router.register(r'usuarios',        UsuarioViewSet,        basename='usuario')
router.register(r'usuario-roles',   UsuarioRolViewSet,     basename='usuario-rol')
router.register(r'coordinadores',   CoordinadorViewSet,    basename='coordinador')

# Organización Política
router.register(r'tipos-actor',     TipoActorPoliticoViewSet, basename='tipo-actor')
router.register(r'comites',         ComiteBaseViewSet,     basename='comite')

# Interesados
router.register(r'interesados',     InteresadoViewSet,     basename='interesado')
router.register(r'interacciones',   InteraccionViewSet,    basename='interaccion')

# Eventos
router.register(r'tipos-evento',    TipoEventoViewSet,     basename='tipo-evento')
router.register(r'eventos',         EventoViewSet,         basename='evento')
router.register(r'participaciones', ParticipacionViewSet,  basename='participacion')

# Postulación
router.register(r'postulaciones',   PostulacionPersoneroViewSet, basename='postulacion')

# Capacitación
router.register(r'capacitaciones',            CapacitacionViewSet,           basename='capacitacion')
router.register(r'postulacion-capacitaciones', PostulacionCapacitacionViewSet, basename='postulacion-capacitacion')

# Evaluación
router.register(r'evaluaciones',    EvaluacionViewSet,         basename='evaluacion')
router.register(r'intentos',        IntentoEvaluacionViewSet,  basename='intento')

# Credencial
router.register(r'credenciales',    CredencialViewSet,     basename='credencial')

# Estructura Electoral
router.register(r'centros-votacion', CentroVotacionViewSet, basename='centro-votacion')
router.register(r'mesas',            MesaSufragioViewSet,   basename='mesa')

# Asignación
router.register(r'tipos-asignacion',  TipoAsignacionViewSet,    basename='tipo-asignacion')
router.register(r'asignaciones',      AsignacionPersoneroViewSet, basename='asignacion')

urlpatterns = [
    path('api/', include(router.urls)),
]