from sqlalchemy import Column, Integer, String, Float, DateTime, Text, Boolean
from sqlalchemy.sql import func
from app.database import Base

class UsuarioBoliviano(Base):
    __tablename__ = "usuarios"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, index=True)
    ciudad = Column(String(50))  # La Paz, Cochabamba, Santa Cruz, etc.
    edad = Column(Integer)
    ocupacion = Column(String(100))
    nivel_educacion_financiera = Column(Integer, default=1)  # 1-5
    ahorros_bs = Column(Float, default=0.0)
    fecha_registro = Column(DateTime(timezone=True), server_default=func.now())
    esta_activo = Column(Boolean, default=True)

class DatosEconomicosBolivia(Base):
    __tablename__ = "datos_economicos"
    
    id = Column(Integer, primary_key=True, index=True)
    fecha = Column(DateTime, unique=True, index=True)
    tipo_cambio_bs_usd = Column(Float)  # Tipo de cambio oficial
    inflacion_mensual = Column(Float)   # Inflación %
    salario_minimo_bs = Column(Float)
    fuente = Column(String(100))  # BCB, INE, etc.

class SimulacionUsuario(Base):
    __tablename__ = "simulaciones"
    
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, index=True)
    monto_inicial_bs = Column(Float)
    fecha_inicio = Column(DateTime)
    fecha_fin = Column(DateTime)
    escenario_economico = Column(String(50))  # "conservador", "moderado", "arriesgado"
    resultado_final_bs = Column(Float)
    resultado_final_usdt = Column(Float)
    perdida_evitada_bs = Column(Float)
    fecha_simulacion = Column(DateTime(timezone=True), server_default=func.now())