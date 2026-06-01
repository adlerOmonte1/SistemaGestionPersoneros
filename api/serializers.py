from rest_framework import serializers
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

class DepartamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Departamento
        fields = '__all__'


class ProvinciaSerializer(serializers.ModelSerializer):
    departamento_nombre = serializers.CharField(source='departamento.nombre', read_only=True)

    class Meta:
        model = Provincia
        fields = '__all__'


class DistritoSerializer(serializers.ModelSerializer):
    provincia_nombre = serializers.CharField(source='provincia.nombre', read_only=True)

    class Meta:
        model = Distrito
        fields = '__all__'


class ZonaSerializer(serializers.ModelSerializer):
    distrito_nombre = serializers.CharField(source='distrito.nombre', read_only=True)

    class Meta:
        model = Zona
        fields = '__all__'


# ==========================================
# SEGURIDAD
# ==========================================

class RolSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rol
        fields = '__all__'


class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Usuario
        fields = '__all__'
        extra_kwargs = {
            'password': {'write_only': True}
        }


class UsuarioRolSerializer(serializers.ModelSerializer):
    usuario_nombre = serializers.CharField(source='usuario.__str__', read_only=True)
    rol_nombre     = serializers.CharField(source='rol.nombre',      read_only=True)

    class Meta:
        model  = UsuarioRol
        fields = '__all__'


class CoordinadorSerializer(serializers.ModelSerializer):
    usuario_nombre = serializers.CharField(source='usuario.__str__', read_only=True)
    zona_nombre    = serializers.CharField(source='zona.nombre',     read_only=True)

    class Meta:
        model  = Coordinador
        fields = '__all__'


# ==========================================
# ORGANIZACIÓN POLÍTICA
# ==========================================

class TipoActorPoliticoSerializer(serializers.ModelSerializer):
    class Meta:
        model  = TipoActorPolitico
        fields = '__all__'


class ComiteBaseSerializer(serializers.ModelSerializer):
    zona_nombre = serializers.CharField(source='zona.nombre', read_only=True)

    class Meta:
        model  = ComiteBase
        fields = '__all__'


# ==========================================
# INTERESADOS
# ==========================================

class InteresadoSerializer(serializers.ModelSerializer):
    coordinador_nombre = serializers.CharField(source='coordinador.__str__', read_only=True)
    tipo_actor_nombre  = serializers.CharField(source='tipo_actor.nombre',   read_only=True)
    comite_nombre      = serializers.CharField(source='comite.nombre',       read_only=True)

    class Meta:
        model  = Interesado
        fields = '__all__'


# ==========================================
# INTERACCIONES
# ==========================================

class InteraccionSerializer(serializers.ModelSerializer):
    interesado_nombre = serializers.CharField(source='interesado.__str__', read_only=True)

    class Meta:
        model  = Interaccion
        fields = '__all__'


# ==========================================
# EVENTOS
# ==========================================

class TipoEventoSerializer(serializers.ModelSerializer):
    class Meta:
        model  = TipoEvento
        fields = '__all__'


class EventoSerializer(serializers.ModelSerializer):
    tipo_evento_nombre = serializers.CharField(source='tipo_evento.nombre', read_only=True)

    class Meta:
        model  = Evento
        fields = '__all__'


# ==========================================
# PARTICIPACIÓN
# ==========================================

class ParticipacionSerializer(serializers.ModelSerializer):
    interesado_nombre = serializers.CharField(source='interesado.__str__', read_only=True)
    evento_nombre     = serializers.CharField(source='evento.nombre',      read_only=True)

    class Meta:
        model  = Participacion
        fields = '__all__'


# ==========================================
# POSTULACIÓN
# ==========================================

class PostulacionPersoneroSerializer(serializers.ModelSerializer):
    interesado_nombre = serializers.CharField(source='interesado.__str__', read_only=True)

    class Meta:
        model  = PostulacionPersonero
        fields = '__all__'


# ==========================================
# CAPACITACIÓN VIRTUAL
# ==========================================

class CapacitacionSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Capacitacion
        fields = '__all__'


class PostulacionCapacitacionSerializer(serializers.ModelSerializer):
    postulacion_str  = serializers.CharField(source='postulacion.__str__',  read_only=True)
    capacitacion_str = serializers.CharField(source='capacitacion.__str__', read_only=True)

    class Meta:
        model  = PostulacionCapacitacion
        fields = '__all__'


# ==========================================
# TEST / EVALUACIÓN
# ==========================================

class EvaluacionSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Evaluacion
        fields = '__all__'


class IntentoEvaluacionSerializer(serializers.ModelSerializer):
    postulacion_str = serializers.CharField(source='postulacion.__str__', read_only=True)
    evaluacion_str  = serializers.CharField(source='evaluacion.__str__',  read_only=True)

    class Meta:
        model  = IntentoEvaluacion
        fields = '__all__'


# ==========================================
# CREDENCIAL
# ==========================================

class CredencialSerializer(serializers.ModelSerializer):
    postulacion_str = serializers.CharField(source='postulacion.__str__', read_only=True)

    class Meta:
        model  = Credencial
        fields = '__all__'


# ==========================================
# ESTRUCTURA ELECTORAL
# ==========================================

class CentroVotacionSerializer(serializers.ModelSerializer):
    zona_nombre = serializers.CharField(source='zona.nombre', read_only=True)

    class Meta:
        model  = CentroVotacion
        fields = '__all__'


class MesaSufragioSerializer(serializers.ModelSerializer):
    centro_nombre = serializers.CharField(source='centro_votacion.__str__', read_only=True)

    class Meta:
        model  = MesaSufragio
        fields = '__all__'


# ==========================================
# ASIGNACIÓN
# ==========================================

class TipoAsignacionSerializer(serializers.ModelSerializer):
    class Meta:
        model  = TipoAsignacion
        fields = '__all__'


class AsignacionPersoneroSerializer(serializers.ModelSerializer):
    postulacion_str     = serializers.CharField(source='postulacion.__str__',    read_only=True)
    tipo_asignacion_str = serializers.CharField(source='tipo_asignacion.nombre', read_only=True)

    class Meta:
        model  = AsignacionPersonero
        fields = '__all__'